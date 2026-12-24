import Foundation
import JavaScriptCore

public nonisolated struct CoreError: LocalizedError {
    public let errorDescription: String?
    public init(_ message: String) { errorDescription = message }
}

/// The shared rules of the web UI (core/bridge.js), run by JavaScriptCore. One context on the main thread.
public final class ScriptCore {
    private let call: JSValue
    private let context: JSContext

    public init(source: String) throws {
        guard let context = JSContext() else { throw CoreError("JavaScriptCore lässt sich nicht starten.") }
        var failure: String?
        context.exceptionHandler = { _, value in failure = value?.toString() }
        // history.js creates an encoder when it loads; the app never uses it.
        context.evaluateScript("globalThis.TextEncoder ||= class { encode(s) { return { length: unescape(encodeURIComponent(s)).length }; } };")
        context.evaluateScript(source)
        guard failure == nil, let call = context.evaluateScript("fisi.call"), !call.isUndefined else {
            throw CoreError("Der Kern der App ist beschädigt: \(failure ?? "Einstieg fehlt")")
        }
        self.context = context
        self.call = call
    }

    private nonisolated struct Answer<T: Decodable>: Decodable { let ok: T?; let error: String? }

    public func run<T: Decodable>(_ name: String, _ argument: some Encodable = JSON.null, as type: T.Type = T.self) throws -> T {
        let json = String(decoding: try JSONEncoder().encode(argument), as: UTF8.self)
        guard let out = call.call(withArguments: [name, json])?.toString() else { throw CoreError("Keine Antwort vom Kern (\(name)).") }
        let answer = try JSONDecoder().decode(Answer<T>.self, from: Data(out.utf8))
        if let error = answer.error { throw CoreError(error) }
        if let ok = answer.ok { return ok }
        if let none = Optional<Never>.none as? T { return none }     // T is optional and the answer was null
        return try JSONDecoder().decode(T.self, from: Data("null".utf8))
    }
}
