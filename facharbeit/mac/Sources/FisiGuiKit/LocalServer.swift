import Foundation

/// The Python server of the web UI as a child process (same start as the Tauri app, see desktop/src-tauri/src/lib.rs).
/// Its stdin stays open: when the app dies, the pipe closes and the server stops by itself.
public final class LocalServer {
    public struct Address: Equatable, Sendable { public let base: URL; public let token: String }

    private var process: Process?
    private var input: Pipe?

    public init() {}

    public var isRunning: Bool { process?.isRunning ?? false }

    /// `FISI-GUI läuft: http://127.0.0.1:8765/#t=TOKEN`
    public nonisolated static func address(in line: String) -> Address? {
        guard let match = line.firstMatch(of: ##/(http://127\.0\.0\.1:\d+)/#t=([\w-]+)/##),
              let base = URL(string: String(match.1)) else { return nil }
        return Address(base: base, token: String(match.2))
    }

    public func start(root: URL, project: URL, onExit: @escaping @MainActor () -> Void) async throws -> Address {
        stopNow()
        let path = await Self.searchPath()
        let python = try await Self.python(in: path)
        try FileManager.default.createDirectory(at: project, withIntermediateDirectories: true)

        let process = Process(), input = Pipe(), output = Pipe(), errors = Pipe()
        process.executableURL = python
        process.arguments = [root.appending(path: "gui/fisi-gui.py").path, "--project", project.path,
                             "--skill", root.appending(path: "abschlussarbeit").path, "--no-browser", "--exit-on-eof"]
        var env = ProcessInfo.processInfo.environment
        env["PATH"] = path
        env["PYTHONDONTWRITEBYTECODE"] = "1"      // the signed bundle must not change
        env["PYTHONUNBUFFERED"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"
        env["FISI_CLAUDE_UNSAFE"] = nil
        process.environment = env
        process.standardInput = input
        process.standardOutput = output
        process.standardError = errors

        let tail = Tail()
        errors.fileHandleForReading.readabilityHandler = { handle in
            let data = handle.availableData
            if data.isEmpty { handle.readabilityHandler = nil } else { tail.add(data) }
        }
        // Every line is read for as long as the server runs: a full pipe would block it.
        let found = AsyncStream<Address> { continuation in
            let lines = Tail()
            output.fileHandleForReading.readabilityHandler = { handle in
                let data = handle.availableData
                if data.isEmpty { handle.readabilityHandler = nil; continuation.finish(); return }
                lines.add(data)
                if let address = Self.address(in: lines.text) { continuation.yield(address) }
            }
        }
        process.terminationHandler = { [weak self] ended in
            Task { @MainActor in
                guard let self, self.process === ended else { return }   // stopped on purpose or replaced
                self.process = nil
                onExit()
            }
        }
        try process.run()
        self.process = process
        self.input = input
        let watchdog = Task { try await Task.sleep(for: .seconds(20)); process.terminate() }
        defer { watchdog.cancel() }
        for await address in found { return address }
        self.process = nil
        let reason = tail.text.trimmingCharacters(in: .whitespacesAndNewlines).split(separator: "\n").last.map(String.init)
        throw CoreError("Der lokale Server ist nicht gestartet. \(reason ?? "")")
    }

    /// SIGTERM, up to three seconds of patience, then SIGKILL. Running Claude jobs end with the server.
    public func stopNow() {
        guard let process else { return }
        self.process = nil
        try? input?.fileHandleForWriting.close()
        input = nil
        guard process.isRunning else { return }
        process.terminate()
        let end = Date.now.addingTimeInterval(3)
        while process.isRunning, Date.now < end { usleep(50_000) }
        if process.isRunning { kill(process.processIdentifier, SIGKILL) }
    }

    // MARK: Programs

    /// Apps started from the Finder get a bare PATH; the login shell knows where claude, pandoc and python are.
    /// FISI_PATH replaces the search, so that a test can start the app on a Mac without Python.
    static func searchPath() async -> String {
        if let only = ProcessInfo.processInfo.environment["FISI_PATH"] { return only }
        let home = NSHomeDirectory()
        let shell = ProcessInfo.processInfo.environment["SHELL"] ?? "/bin/zsh"
        let own = await output(of: URL(fileURLWithPath: shell), ["-lc", "printf %s \"$PATH\""], seconds: 5) ?? ""
        let extra = ["\(home)/.local/bin", "\(home)/.claude/local", "\(home)/.npm-global/bin", "/opt/homebrew/bin", "/usr/local/bin", "/usr/bin", "/bin"]
        var seen = Set<String>()
        return ((own.split(separator: "\n").last.map { $0.split(separator: ":").map(String.init) } ?? []) + extra)
            .filter { $0.hasPrefix("/") && seen.insert($0).inserted }.joined(separator: ":")
    }

    static func python(in path: String) async throws -> URL {
        var old = false
        for folder in path.split(separator: ":") {
            let url = URL(fileURLWithPath: "\(folder)/python3")
            guard FileManager.default.isExecutableFile(atPath: url.path) else { continue }
            // Without the command line tools /usr/bin/python3 only opens Apple's installer.
            if folder == "/usr/bin", await output(of: URL(fileURLWithPath: "/usr/bin/xcode-select"), ["-p"], seconds: 5) == nil { continue }
            if await output(of: url, ["-c", "import sys; sys.exit(sys.version_info < (3, 10))"], seconds: 10) != nil { return url }
            old = true
        }
        throw CoreError((old ? "Python 3 ist zu alt. " : "Python 3 fehlt. ")
            + "Die Prüfungen brauchen Python ab Version 3.10. Du bekommst es kostenlos auf python.org. "
            + "Ohne Installation geht es in der Web-Version im Browser, dort aber ohne Export und ohne Claude Code.")
    }

    /// Standard output of a short command; nil if it failed or took too long.
    nonisolated static func output(of url: URL, _ arguments: [String], seconds: Double) async -> String? {
        await withCheckedContinuation { continuation in
            DispatchQueue.global().async {
                let process = Process(), pipe = Pipe()
                process.executableURL = url
                process.arguments = arguments
                process.standardOutput = pipe
                process.standardError = FileHandle.nullDevice
                process.standardInput = FileHandle.nullDevice
                do { try process.run() } catch { continuation.resume(returning: nil); return }
                // Not until the end of the pipe: a background process of the shell profile may keep it open for good.
                let end = pipe.fileHandleForReading.fileDescriptor, limit = Date.now.addingTimeInterval(seconds)
                _ = fcntl(end, F_SETFL, O_NONBLOCK)
                var data = Data(), buffer = [UInt8](repeating: 0, count: 4096)
                while true {
                    let ended = !process.isRunning      // asked before reading, so nothing written until then is missed
                    while data.count < 1_000_000 {
                        let n = read(end, &buffer, buffer.count)
                        if n <= 0 { break }
                        data.append(contentsOf: buffer[..<n])
                    }
                    if ended { break }
                    if Date.now > limit { kill(process.processIdentifier, SIGKILL); continuation.resume(returning: nil); return }
                    usleep(10_000)
                }
                continuation.resume(returning: process.terminationStatus == 0 ? String(decoding: data, as: UTF8.self) : nil)
            }
        }
    }
}

/// The last part of a stream, filled from a background queue.
private nonisolated final class Tail: @unchecked Sendable {
    private let lock = NSLock()
    private var data = Data()
    func add(_ more: Data) { lock.withLock { data.append(more); if data.count > 20_000 { data = Data(data.suffix(10_000)) } } }
    var text: String { lock.withLock { String(decoding: data, as: UTF8.self) } }
}
