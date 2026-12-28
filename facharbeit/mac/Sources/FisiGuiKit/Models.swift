import Foundation

// Shapes of the server's answers and of core/bridge.js. Field names are theirs, so nothing needs mapping.

public nonisolated struct Info: Codable, Sendable {
    public struct Mode: Codable, Sendable, Identifiable {
        public let key, label, purpose, not_for, input, without_input: String
        public let chat: Bool
        public var id: String { key }
    }
    public struct Action: Codable, Sendable, Identifiable { public let key, label, purpose: String; public var id: String { key } }
    public struct Phase: Codable, Sendable, Identifiable {
        public let key, label, hint: String
        public let modes, actions: [String]
        public var id: String { key }
    }
    public struct Beruf: Codable, Sendable, Identifiable {
        public let key, kurz, name, fundstelle: String
        public let max_stunden: Double?
        public var id: String { key }
        public var fachrichtung: String { name.replacingOccurrences(of: "Fachinformatiker/-in Fachrichtung ", with: "") }
    }
    /// `suchwoerter` and `seiten` go back to the JavaScript core as they came: without them no chamber is recognised.
    public struct Kammer: Codable, Sendable, Identifiable { public let key, name, hinweis: String; public let suchwoerter: [String]?; public let seiten: String?; public let prueferpraxis_berufe: [String]?; public var id: String { key } }
    public struct Profil: Codable, Sendable {
        public var beruf, kammer: String
        public init(beruf: String, kammer: String) { (self.beruf, self.kammer) = (beruf, kammer) }
    }
    /// There is a standard profession, but no standard chamber: the learner sets it.
    public struct Standard: Codable, Sendable { public let beruf: String }
    public struct Profiles: Codable, Sendable { public let berufe: [Beruf]; public let kammern: [Kammer]; public let standard: Standard }

    public let skill_dir, project_dir: String
    public let skill_version, claude: String?
    public let claude_unsafe: Bool
    public let tools: [String: Bool]
    public let profiles: Profiles
    public let modes: [Mode]
    public let actions: [Action]
    public let phases: [Phase]

    public func mode(_ key: String) -> Mode? { modes.first { $0.key == key } }
    public func action(_ key: String) -> Action? { actions.first { $0.key == key } }
}

public nonisolated enum Weight: String, Codable, Sendable { case immer, strict, hinweis }

public nonisolated struct Line: Codable, Sendable, Hashable { public let zeile: Int?; public let text: String }
public nonisolated struct Difference: Codable, Sendable { public let behoben, offen, neu: [Line] }

public nonisolated struct Overview: Codable, Sendable {
    public struct Goal: Codable, Sendable { public let art: String; public let feld, id, name, rolle, phase: String? }
    public struct Step: Codable, Sendable, Identifiable {
        public let id, titel, warum, knopf: String
        public let ziel: Goal
        public let fertig: Bool
        public let selbst: Bool?
    }
    public struct Etappe: Codable, Sendable, Identifiable {
        public let key, label: String
        public let schritte: [Step]
        public let naechster: Step?
        public let erledigt, uebersprungen: Bool
        public var id: String { key }
    }
    public struct Station: Codable, Sendable, Identifiable {
        public struct Termin: Codable, Sendable { public let text, rest: String; public let offen, vorschlag: Bool }
        public let key, label, status: String
        public let steps: [Bool]
        public let skipped, erledigt, current: Bool
        public let termin: Termin?
        public var id: String { key }
    }
    public struct Termin: Codable, Sendable, Identifiable {
        public struct Quelle: Codable, Sendable { public let name, url, stand: String }
        public let key, label, wert, herkunft: String
        public let hinweis: String?
        public let quelle: Quelle?
        public var id: String { key }
    }
    public struct Punkt: Codable, Sendable, Identifiable { public let id, stufe, warum, text, wortlaut: String; public let erledigt: Bool }
    public struct Aufgabe: Codable, Sendable, Identifiable {
        public let id, titel, grund, handgriff: String
        public let gewicht: Weight
        public let hinweis, luecke: Bool
        public let befunde: [Line]
    }
    public struct Lauf: Codable, Sendable {
        public let datei, zeit: String
        public let geaendert: Bool
        public let aufgaben: [Aufgabe]
        public let ausgeblendet: Int
        public let vergleich: Difference?
    }
    public struct KiBefund: Codable, Sendable, Identifiable {
        public let index: Int
        public let titel, art, status, datei, ort, zitat, hinweis, bemerkung: String
        public let zeile: Int?
        public let genau, vorhanden: Bool
        public var id: Int { index }
    }
    public struct Anforderung: Codable, Sendable, Identifiable { public let id, text, stand: String }

    /// The chamber the learner has set; `key` is empty without one. `hinweis`: what is open about it.
    public struct Kammer: Codable, Sendable { public let key, name: String; public let hinweis: ChamberNotice? }

    public let gestartet: Bool
    public let kammer: Kammer
    public let rollen: [String: String]
    public let fakten: [String: String]
    public let etappen: [Etappe]
    public let strecke: [Station]
    public let termine: [Termin]
    public let checklisten: [String: [Punkt]]
    public let laeufe: [String: Lauf?]
    public let kiTitel: String
    public let ki: [KiBefund]
    public let abgleich: [Anforderung]

    public func lauf(_ rolle: String) -> Lauf? { laeufe[rolle] ?? nil }
}

public nonisolated struct ChamberNotice: Codable, Sendable { public let text, sub: String; public let knopf: String? }

/// Whether a built file still fits the files it was made from.
public nonisolated struct ExportState: Codable, Sendable {
    public struct Bereich: Codable, Sendable { public let label, wert: String }
    public let datei, stand, titel, sub, hinweis: String
    public let bereiche: [Bereich]
}

/// Parts and target of an export before it is built.
public nonisolated struct ExportPlan: Codable, Sendable {
    public struct Teil: Codable, Sendable { public let teil, zustand, text: String }
    public let ziel: String
    public let teile: [Teil]
    public let stand: ExportState?
}

public nonisolated struct CheckResult: Codable, Sendable {
    public struct Kennzahl: Codable, Sendable { public let label, wert, zusatz: String }
    public struct Befund: Codable, Sendable {
        public let gewicht: Weight
        public let art, befund, stelle, regel, stufe: String
        public let zeile: Int?
        public let zusatz: [String]
    }
    public struct Filter: Codable, Sendable { public let gewicht: Weight; public let label: String }
    public struct Phase: Codable, Sendable { public let zeile: Int?; public let text, stunden: String }
    public struct Paar: Codable, Sendable { public let label, wert: String }
    public struct Warnung: Codable, Sendable { public let text, sub: String }
    public let zustand, titel, sub, grundlage, text, roh, technik: String
    public let ausgabe: ExportState?
    public let kennzahlen: [Kennzahl]
    public let hinweise: [String]
    public let befunde: [Befund]
    public let filter: [Filter]
    public let phasen: [Phase]
    public let stichworte, vermerk: [Paar]
    public let warnung: Warnung?
    public let marken: [String: Weight]
}

public nonisolated struct AfterRun: Codable, Sendable { public let progress: JSON; public let aufgaben: Int?; public let etappe: String; public let vergleich: Difference? }
public nonisolated struct ExportQuestion: Codable, Sendable { public let titel, sub, ki, pruefung: String }

public nonisolated struct Draft: Codable, Sendable {
    public struct Mark: Codable, Sendable, Hashable { public let zeile: Int?; public let gewicht: Weight; public let art, text: String }
    public let status: String
    public let marken: [Mark]
}

// MARK: Guided application

public nonisolated struct PlanRow: Codable, Sendable, Equatable, Identifiable {
    public var id = UUID()
    public var phase, taetigkeiten, stunden: String
    public init(phase: String = "", taetigkeiten: String = "", stunden: String = "") {
        (self.phase, self.taetigkeiten, self.stunden) = (phase, taetigkeiten, stunden)
    }
    enum CodingKeys: String, CodingKey { case phase, taetigkeiten, stunden }
}

/// A field is plain text, or the time plan: rows and the text above them.
public nonisolated enum AntragValue: Codable, Sendable, Equatable {
    case text(String), plan([PlanRow], String)
    private struct Plan: Codable { var rows: [PlanRow]; var text: String }
    public init(from decoder: Decoder) throws {
        let c = try decoder.singleValueContainer()
        if let s = try? c.decode(String.self) { self = .text(s) } else { let p = try c.decode(Plan.self); self = .plan(p.rows, p.text) }
    }
    public func encode(to encoder: Encoder) throws {
        var c = encoder.singleValueContainer()
        switch self {
        case .text(let s): try c.encode(s)
        case .plan(let rows, let text): try c.encode(Plan(rows: rows, text: text))
        }
    }
}

public nonisolated struct AntragForm: Codable, Sendable {
    public struct Einwand: Codable, Sendable { public let titel, stufe, pruefen: String }
    public struct Feld: Codable, Sendable, Identifiable {
        public let nr, titel, beispiel: String
        public let ebene: Int
        public let gruppe, zeitplan: Bool
        public let erwartung, prueffragen: [String]
        public let beanstandungen: [Einwand]
        public var id: String { nr }
    }
    public let fremd: Bool
    public let felder: [Feld]
}
public nonisolated struct AntragRead: Codable, Sendable { public let werte: [String: AntragValue]; public let bekannt: Int; public let sicher: Bool }
public nonisolated struct AntragCheck: Codable, Sendable { public let summe: Double?; public let status: String; public let felder: [String: [String]] }
public nonisolated struct AntragSum: Codable, Sendable { public let ueber: Bool; public let text: String }

// MARK: Calculators

public nonisolated struct CalcRequest: Codable, Sendable { public let params: JSON; public let csv: String? }
public nonisolated struct CalcResult: Codable, Sendable {
    public struct Kopf: Codable, Sendable { public let label, wert: String }
    public struct Balken: Codable, Sendable { public let label: String; public let value: Double }
    public let fehler: String?
    public let kopf: Kopf?
    public let balken: [Balken]
    public let tabelle, text: String
}

// MARK: Library, history, runs

public nonisolated struct Library: Codable, Sendable {
    public struct Item: Codable, Sendable, Identifiable, Hashable { public let name, title: String; public var id: String { name } }
    public let templates, examples, references: [Item]
}

public nonisolated struct FilePreview: Codable, Sendable { public let path: String; public let size: Int; public let text: String?; public let truncated: Bool? }

public nonisolated struct HistorySummary: Codable, Sendable, Identifiable, Hashable {
    public let id, zeit, art, key: String
    public let label, datei, kurz: String?
}

/// What a denied call of export.sh was meant to do; fills the form of the local export.
public nonisolated struct DeniedExport: Codable, Sendable { public let file: String; public let params: [String: JSON] }

public nonisolated struct RunEvent: Codable, Sendable {
    public let kind: String
    public let text, block, model, host: String?
    public let partial, is_error: Bool?
    public let duration_ms, cost_usd: Double?
    public let denials: [String]?
    public let denied_export: DeniedExport?
    public init(kind: String, text: String) {
        (self.kind, self.text) = (kind, text)
        (block, model, host, partial, is_error, duration_ms, cost_usd, denials) = (nil, nil, nil, nil, nil, nil, nil, nil)
        denied_export = nil
    }
}

public nonisolated struct HistoryEntry: Codable, Sendable {
    public let id, zeit, art, key: String
    public let label, datei, kammer, permission, session_id: String?
    public let truncated, reportOmitted: Bool?
    public let exit_code: Int?
    public let events: [RunEvent]?
    public let result: JSON?
    public let dokument: DocumentState?
}

/// Whether the files a conversation started with are still the same.
public nonisolated struct DocumentState: Codable, Sendable {
    public let stand, titel, sub: String
    public let neu: Bool
}

public nonisolated struct RunSnapshot: Codable, Sendable {
    public let events: [RunEvent]
    public let next: Int
    public let done: Bool
    public let session_id, history_id: String?
    public let exit_code: Int?
}

public nonisolated struct RunStart: Codable, Sendable { public let prompt: String; public let system: String?; public let befunde: Bool }
public nonisolated struct Review: Codable, Sendable { public let progress: JSON; public let geaendert: Bool; public let meldung: String }
public nonisolated struct ClaudeStatus: Codable, Sendable {
    public let connected: Bool
    public let via, reason: String?
    /// What keeps a run inside the project folder on this Mac; `system`: also the sandbox of macOS.
    public struct Protection: Codable, Sendable { public let system: Bool; public let text: String }
    public let protection: Protection?
    public init(connected: Bool, via: String? = nil, reason: String? = nil) { (self.connected, self.via, self.reason, self.protection) = (connected, via, reason, nil) }
}
