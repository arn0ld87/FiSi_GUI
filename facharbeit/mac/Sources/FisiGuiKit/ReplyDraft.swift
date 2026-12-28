import Foundation

/// The answer the learner is writing, and what became of the one sent last.
public nonisolated struct ReplyDraft: Sendable {
    public enum Phase: Sendable { case open, running, failed, closed }
    public var text = ""
    public private(set) var phase = Phase.open
    private var sent = ""
    private var closing = false

    public init() {}

    public var canSend: Bool { phase != .running && !trimmed.isEmpty }
    private var trimmed: String { text.trimmingCharacters(in: .whitespacesAndNewlines) }

    /// Takes the text for one run. nil: nothing to send, or a run is under way; so a second click sends nothing.
    /// `closes`: this answer ends the round of an oral exam ("Auswertung", "Zeit um").
    /// `instead`: sends these words and leaves the draft in the field.
    public mutating func take(closes: Bool = false, instead: String? = nil) -> String? {
        guard phase != .running, instead != nil || canSend else { return nil }
        sent = instead ?? trimmed
        if instead == nil { text = "" }
        (closing, phase) = (closes, .running)
        return sent
    }

    /// A run without an answer of the learner, e.g. the first one.
    public mutating func begin() { (sent, closing, phase) = ("", false, .running) }

    /// After a failure the answer is back, unless something new was typed meanwhile.
    public mutating func finish(failed: Bool) {
        guard phase == .running else { return }
        if failed, trimmed.isEmpty { text = sent }
        phase = failed ? .failed : closing ? .closed : .open
        (sent, closing) = ("", false)
    }

    /// Words with which /fisi-fachgespraech ends the questions (modes/fachgespraech.md, step 8).
    public static func endsRound(_ text: String) -> Bool {
        let plain = text.lowercased().trimmingCharacters(in: .whitespacesAndNewlines.union(.punctuationCharacters))
        return ["auswertung", "zeit um", "die zeit ist um", "auswertung bitte", "bitte auswerten"].contains(plain)
    }
}
