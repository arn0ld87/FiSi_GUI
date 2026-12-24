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

    private let api: API
    private let delay: Duration
    private let read: () -> String
    private var dirty = false
    private var over: String??
    private var timer: Task<Void, Never>?
    private var queue: Task<Bool, Never>?

    init(path: String, api: API, delay: Duration, read: @escaping () -> String) {
        (self.path, self.api, self.delay, self.read) = (path, api, delay, read)
    }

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

    func discard() { dirty = false; timer?.cancel(); conflict = nil; state = .saved }

    /// The own text replaces the version that is there now.
    func keepMine() async {
        guard let conflict else { return }
        over = .some(conflict.version)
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
            try await api.save(path, read(), over: over)
            (over, conflict, failure) = (nil, nil, nil)
            if !dirty { state = .saved }
            return true
        } catch {
            dirty = true
            state = .failed
            over = nil
            conflict = (error as? APIError).flatMap { $0.code == nil ? nil : $0 }
            failure = conflict == nil ? error.localizedDescription : nil
            return false
        }
    }
}
