import Foundation
import Observation

/// Saves one file after a pause in typing. Writes run one after another; a failed write keeps the text marked as unsaved.
@Observable public final class DocumentSaver {
    public enum State { case saved, dirty, failed }
    /// Both versions as they were when the save was refused.
    public struct Conflict {
        public let message: String
        /// Text and version of the file; nil: the file is gone.
        public let theirs: TextFile?
        public let mine: String
        public let lines: [DiffLine]
    }
    public enum Side { case mine, theirs }

    public let path: String
    public private(set) var state = State.saved
    /// Someone else changed the file: the learner decides which text stays.
    public private(set) var conflict: Conflict?
    public private(set) var failure: String?

    /// Version of the file this text goes back to; nil: the first save creates the file.
    public private(set) var version: String?
    /// Nothing unsaved and no write under way.
    public var isClean: Bool { state == .saved }

    private var api: API
    private let delay: Duration
    private let read: () throws -> String
    private let onSave: () -> Void
    private var dirty = false
    private var timer: Task<Void, Never>?
    private var queue: Task<Bool, Never>?

    public init(path: String, version: String?, api: API, delay: Duration, read: @escaping () throws -> String, onSave: @escaping () -> Void) {
        (self.path, self.version, self.api, self.delay, self.read, self.onSave) = (path, version, api, delay, read, onSave)
    }

    /// The server was started again. Versions are hashes of the content, so they stay valid.
    public func use(_ api: API) {
        self.api = api
        if !isClean { touch() }
    }

    /// The document was read again and nothing was unsaved.
    public func reread(_ version: String) { self.version = version }

    public func touch() {
        dirty = true
        state = .dirty
        timer?.cancel()
        timer = Task { try? await Task.sleep(for: delay); if !Task.isCancelled { _ = await save() } }
    }

    /// Writes now. True: nothing unsaved is left.
    public func flush() async -> Bool {
        timer?.cancel()
        let ok = await save()
        return ok && dirty ? await flush() : ok      // typed during the write: write once more
    }

    /// Gives the unsaved text up. Call it before the model takes over another text: `read` always gives the current one.
    public func discard() { dirty = false; timer?.cancel(); (conflict, failure) = (nil, nil); state = .saved }

    /// The own text replaces the version the learner has seen. If the file changed once more, that is a new conflict.
    public func keepMine() async {
        guard let conflict else { return }
        version = conflict.theirs?.version
        _ = await flush()
    }

    /// Puts one of the two versions into a new file next to the original. Never replaces a file; returns the new name.
    public func keepCopy(_ side: Side) async throws -> String {
        guard let conflict else { throw APIError(errorDescription: "Es gibt keinen Konflikt mehr.") }
        guard let text = side == .mine ? try read() : conflict.theirs?.text else { throw APIError(errorDescription: "Die Datei gibt es nicht mehr.") }
        let dot = path.lastIndex(of: ".") ?? path.endIndex
        let name = path[..<dot] + (side == .mine ? "-mein-text" : "-dateistand")
        for n in 1...50 {
            do { return try await api.create("\(name)\(n == 1 ? "" : "-\(n)")\(path[dot...])", text).file }
            catch let error as APIError where error.code == "exists" { continue }
        }
        throw APIError(errorDescription: "Es gibt schon 50 Kopien mit diesem Namen.")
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
            guard let refused = error as? APIError, refused.code != nil else {
                (conflict, failure) = (nil, error.localizedDescription)
                return false
            }
            return await compare(refused)
        }
    }

    /// Someone else changed the file. Reads it, so that both versions can be shown. True: they are the same anyway.
    private func compare(_ refused: APIError) async -> Bool {
        var disk: TextFile?
        if refused.version != nil {
            do { disk = try await api.open(path) } catch {
                // Without the other text there is nothing to choose from; the next save tries again.
                (conflict, failure) = (nil, error.localizedDescription)
                return false
            }
        }
        let mine = (try? read()) ?? ""
        if let disk, disk.text == mine {
            (version, dirty, state, conflict, failure) = (disk.version, false, .saved, nil, nil)
            return true
        }
        conflict = Conflict(message: refused.localizedDescription, theirs: disk, mine: mine, lines: DiffLine.compare(theirs: disk?.text ?? "", mine: mine))
        failure = nil
        return false
    }
}
