import Foundation

public nonisolated struct APIError: LocalizedError {
    public let errorDescription: String?
    /// "exists" or "changed" when a save was refused.
    public var code: String?
    /// What is on disk now; nil: the file is gone.
    public var version: String?
    /// HTTP status; nil: the server gave no answer.
    public var status: Int?
}

/// A text and the version it was read with. Whoever holds the text keeps its version and saves with it.
public nonisolated struct TextFile: Decodable, Sendable { public let text, version: String }
public nonisolated struct SavedFile: Decodable, Sendable { public let file, version: String }

/// The HTTP API of the local server (API.md). Saves carry the version a text was opened with, so nobody's change is overwritten.
public final class API {
    private let address: LocalServer.Address
    private let session: URLSession
    /// The project this app shows; the server refuses saves meant for another one.
    private var project = ""
    private var progressProject = ""

    public init(_ address: LocalServer.Address) {
        self.address = address
        let config = URLSessionConfiguration.ephemeral
        config.timeoutIntervalForRequest = 600       // an export may take minutes
        session = URLSession(configuration: config)
    }

    public func get<T: Decodable>(_ path: String, _ query: [String: String] = [:]) async throws -> T {
        var parts = URLComponents(url: address.base.appending(path: path), resolvingAgainstBaseURL: false)!
        if !query.isEmpty {
            parts.queryItems = query.map { URLQueryItem(name: $0, value: $1) }
            parts.percentEncodedQuery = parts.percentEncodedQuery?.replacingOccurrences(of: "+", with: "%2B")   // the server reads + as a space
        }
        return try await send(URLRequest(url: parts.url!))
    }

    public func post<T: Decodable>(_ path: String, _ body: some Encodable) async throws -> T {
        var request = URLRequest(url: address.base.appending(path: path))
        request.httpMethod = "POST"
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        request.httpBody = try JSONEncoder().encode(body)
        return try await send(request)
    }

    private func send<T: Decodable>(_ original: URLRequest) async throws -> T {
        var request = original
        request.setValue(address.token, forHTTPHeaderField: "X-Fisi-Token")
        let data: Data, response: URLResponse
        do { (data, response) = try await session.data(for: request) }
        catch let error as URLError where error.code != .cancelled { throw APIError(errorDescription: "Der lokale Server antwortet nicht.") }
        let status = (response as? HTTPURLResponse)?.statusCode ?? 0
        guard (200..<300).contains(status) else {
            let body = (try? JSONDecoder().decode(JSON.self, from: data)) ?? .null
            throw APIError(errorDescription: body["error"].string ?? "HTTP \(status)", code: body["code"].string, version: body["version"].string, status: status)
        }
        return try JSONDecoder().decode(T.self, from: data)
    }

    // MARK: Project

    public func state() async throws -> JSON { showing(try await get("/api/state")) }
    public func setProject(_ path: String) async throws -> JSON { showing(try await post("/api/project", ["path": path])) }
    private func showing(_ info: JSON) -> JSON {
        project = info["project_dir"].string ?? ""
        return info
    }

    public func files() async throws -> [String] {
        struct Files: Decodable { let files: [String] }
        return (try await get("/api/files") as Files).files
    }

    // MARK: Text

    public func open(_ path: String) async throws -> TextFile { try await get("/api/text", ["path": path]) }

    /// Replaces the file if it still has `version`; nil: the file must not exist yet.
    @discardableResult
    public func save(_ path: String, _ text: String, version: String?) async throws -> SavedFile {
        try await post("/api/text", ["path": .string(path), "text": .string(text),
                                     "version": version.map(JSON.string) ?? .null, "project": .string(project)] as JSON)
    }

    /// Creates a file. A taken name fails with code "exists" and the version that is there.
    @discardableResult
    public func create(_ path: String, _ text: String) async throws -> SavedFile { try await save(path, text, version: nil) }

    // MARK: Progress

    public func progress() async throws -> JSON {
        let answer: JSON = try await get("/api/progress")
        progressProject = answer["project"].string ?? ""
        return answer["progress"]
    }

    public func saveProgress(_ progress: JSON) async throws {
        let answer: JSON = try await post("/api/progress", ["progress": progress, "project": .string(progressProject)] as JSON)
        // Never drop a save silently: the server refuses one that was made for another project.
        if answer["stale"] == .bool(true) { throw APIError(errorDescription: "Nicht gespeichert: Der Projektordner wurde inzwischen gewechselt.") }
    }
}
