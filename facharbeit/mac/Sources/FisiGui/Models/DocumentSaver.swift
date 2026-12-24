import FisiGuiKit
import Foundation
import Observation

/// Saves one file after a pause in typing. Writes run one after another; a failed write keeps the text marked as unsaved.
@Observable final class DocumentSaver {
    enum State { case saved, dirty, failed }
    let path: String
    private(set) var state = State.saved
    /// Someone else changed the file: the learner decides which text stays.
    private(set) var conflict: APIError?
    private(set) var failure: String?

    /// Version of the file this text goes back to; nil: the first save creates the file.
    private(set) var version: String?
    /// Nothing unsaved and no write under way.
    var isClean: Bool { state == .saved }

    private var api: API
    private let delay: Duration
    private let read: () throws -> String
    private let onSave: () -> Void
    private var dirty = false
    private var timer: Task<Void, Never>?
    private var queue: Task<Bool, Never>?

    init(path: String, version: String?, api: API, delay: Duration, read: @escaping () throws -> String, onSave: @escaping () -> Void) {
        (self.path, self.version, self.api, self.delay, self.read, self.onSave) = (path, version, api, delay, read, onSave)
    }

    /// The server was started again. Versions are hashes of the content, so they stay valid.
    func use(_ api: API) {
        self.api = api
        if !isClean { touch() }
    }

    /// The document was read again and nothing was unsaved.
    func reread(_ version: String) { self.version = version }

    func touch() {
        dirty = true
        state = .dirty
        timer?.cancel()
        timer = Task { try? await Task.sleep(for: delay); if !Task.isCancelled { _ = await save() } }
    }

    /// Writes now. True: nothing unsaved is left.
    func flush() async -> Bool {
        timer?.cancel()
        let ok = await save()
        return ok && dirty ? await flush() : ok      // typed during the write: write once more
    }

    /// Gives the unsaved text up. Call it before the model takes over another text: `read` always gives the current one.
    func discard() { dirty = false; timer?.cancel(); (conflict, failure) = (nil, nil); state = .saved }

    /// The own text replaces the version that is there now.
    func keepMine() async {
        guard let conflict else { return }
        version = conflict.version
        _ = await flush()
    }

    private func save() async -> Bool {
        let before = queue
        let task = Task { _ = await before?.value; return await write() }
        queue = task
        return await task.value
    }

    private func write() async -> Bool {
        guard dirty else { return true }
        dirty = false
        do {
            version = try await api.save(path, try read(), version: version).version
            (conflict, failure) = (nil, nil)
            if !dirty { state = .saved }
            onSave()
            return true
        } catch {
            dirty = true
            state = .failed
            conflict = (error as? APIError).flatMap { $0.code == nil ? nil : $0 }
            failure = conflict == nil ? error.localizedDescription : nil
            return false
        }
    }
}
