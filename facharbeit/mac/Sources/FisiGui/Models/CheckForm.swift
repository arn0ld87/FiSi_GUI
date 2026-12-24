import FisiGuiKit
import Foundation
import Observation

/// Input and result of one local action. Lives in the app model, so it survives switching views.
@Observable final class CheckForm {
    let key: String
    private unowned let app: AppModel
    var values: [String: String]
    var flags: [String: Bool] = [:]
    private(set) var busy = false
    private(set) var result: CheckResult?
    private(set) var resultFile = ""
    private(set) var error: String?
    private(set) var after: AfterRun?
    private(set) var question: ExportQuestion?
    private var preset: Task<Void, Never>?

    init(_ key: String, app: AppModel) {
        (self.key, self.app) = (key, app)
        switch key {
        case "check_antrag":
            let standard = app.info.profiles.standard
            values = ["beruf": standard.beruf, "kammer": standard.kammer]
            // The project file decides; without it the standard stays. Submitting waits for this.
            preset = Task {
                let own = await app.profile()
                if !own.beruf.isEmpty { values["beruf"] = own.beruf }
                if !own.kammer.isEmpty { values["kammer"] = own.kammer }
            }
        case "export": values = ["format": "pdf"]
        case "wirtschaftlichkeit": values = ["sub": "amort"]
        default: values = [:]
        }
    }

    var button: String {
        ["check_antrag": "Antrag prüfen", "check_doc": "Dokument prüfen", "check_pdf": "PDF messen",
         "wirtschaftlichkeit": "Rechnen", "export": "Exportieren"][key] ?? "Ausführen"
    }
    var needsFile: Bool { key != "wirtschaftlichkeit" || values["sub"] == "nwa" }
    var fileNote: String {
        if !needsFile { return "Diese Rechnung braucht keine Datei." }
        return app.file.isEmpty ? "Oben in der Leiste eine Datei wählen." : "Datei: \(app.file)"
    }

    /// Fields of the calculation that is not chosen must not reach the script.
    private static let fields = ["amort": ["investition", "einsparung", "laufend", "periode"], "kosten": ["posten"], "nwa": ["skala"],
                                 "tco": ["jahre", "alternativen"], "strom": ["watt", "preis", "stunden"]]

    func run(confirmed: Bool = false) async {
        guard !busy else { return }
        busy = true
        defer { busy = false }
        await preset?.value
        (error, question) = (nil, nil)
        let epoch = app.epoch, file = needsFile ? app.file : ""
        if needsFile, file.isEmpty { error = "Wähle zuerst oben in der Leiste die Datei."; result = nil; return }
        var params: [String: JSON] = flags.mapValues(JSON.bool)
        let own = key == "wirtschaftlichkeit" ? Set((Self.fields[values["sub"] ?? ""] ?? []) + ["sub"]) : nil
        for (name, value) in values where own?.contains(name) ?? true { params[name] = .string(value) }
        if needsFile { params["file"] = .string(file) }
        do {
            guard await app.flush() else { throw CoreError("Ein Text ist noch nicht gespeichert.") }
            if key == "export", !confirmed {
                question = try app.core.run("exportQuestion", ["progress": app.progress, "file": .string(file), "text": .string(await app.text(file))] as JSON)
                if question != nil { result = nil; return }
            }
            let raw: JSON = try await app.api.post("/api/script", ["action": .string(key), "params": .object(params)] as JSON)
            guard epoch == app.epoch else { return }      // the project changed meanwhile
            let shown: CheckResult = try app.core.run("result", ["ergebnis": raw, "datei": .string(file), "stand": .string(app.info.skill_version ?? "")] as JSON)
            (result, resultFile, after) = (shown, file, nil)
            if !file.isEmpty { app.markers[file] = Dictionary(uniqueKeysWithValues: shown.marken.compactMap { k, v in Int(k).map { ($0, v) } }) }
            if ["check_antrag", "check_doc"].contains(key), case .array = raw["report"]["befunde"] {
                let outcome: AfterRun = try app.core.run("afterRun", ["progress": app.progress, "action": .string(key), "file": .string(file),
                                                                      "report": raw["report"], "text": .string(await app.text(file))] as JSON)
                after = outcome
                await app.keep(outcome.progress)
            }
            if key == "export", shown.zustand == "ok" { try await app.reloadFiles(); app.say("Export geschrieben") }
        } catch { (self.error, result) = (error.localizedDescription, nil) }
        await app.reloadHistoryCount()
    }
}
