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
    /// What the export would build with the values chosen now.
    private(set) var plan: ExportPlan?
    private(set) var planError = ""
    private var planTurn = 0
    private var preset: Task<Void, Never>?
    private var profile: Info.Profil?
    /// What the chamber of the project says about the length of the documentation; empty when unknown.
    private(set) var pageRule = ""

    init(_ key: String, app: AppModel) {
        (self.key, self.app) = (key, app)
        switch key {
        case "check_antrag":
            values = ["beruf": app.info.profiles.standard.beruf, "kammer": ""]
            readProfile()
        case "check_doc", "check_pdf": values = [:]; readProfile()
        case "export": values = ["format": "pdf"]
        case "wirtschaftlichkeit": values = ["sub": "amort"]
        default: values = [:]
        }
    }

    /// The project file decides. Without a profession there the standard stays; the chamber has none. Submitting waits for this.
    /// Read again whenever the form is shown; a choice made here stays until the project file says something new.
    func readProfile() {
        if key == "check_doc" || key == "check_pdf" {
            preset = Task { [before = preset] in
                await before?.value
                let own = await app.profile()
                if profile != nil && (profile?.beruf != own.beruf || profile?.kammer != own.kammer) {
                    values["min_pages"] = nil
                    values["max_pages"] = nil
                }
                values["kammer"] = key == "check_doc" ? own.kammer : nil
                profile = own
                pageRule = await app.pageRule(own)
            }
            return
        }
        guard key == "check_antrag" else { return }
        preset = Task { [before = preset] in
            await before?.value
            let own = await app.profile(), standard = app.info.profiles.standard
            if own.beruf != profile?.beruf {
                if profile != nil { values["max_stunden"] = nil }
                values["beruf"] = own.beruf.isEmpty ? standard.beruf : own.beruf
            }
            values["kammer"] = own.kammer
            profile = own
        }
    }

    /// Asks the server for the parts and the state of the target. Only the answer to the latest question counts.
    func loadPlan() async {
        guard key == "export" else { return }
        planTurn += 1
        let turn = planTurn, epoch = app.epoch, file = app.file
        guard file.lowercased().hasSuffix(".md") else { (plan, planError) = (nil, ""); return }
        var params: [String: JSON] = flags.mapValues(JSON.bool)
        for (name, value) in values { params[name] = .string(value) }
        params["file"] = .string(file)
        do {
            let raw: JSON = try await app.api.post("/api/export/plan", ["params": .object(params), "kammer": .string(await app.profile().kammer)] as JSON)
            let new: ExportPlan = try app.core.run("exportPlan", raw)
            guard turn == planTurn, epoch == app.epoch else { return }
            (plan, planError) = (new, "")
        } catch {
            guard turn == planTurn, epoch == app.epoch else { return }
            (plan, planError) = (nil, error.localizedDescription)
        }
    }

    /// Changes whenever the plan has to be asked for again.
    var planStamp: String {
        let chosen = values.sorted { $0.key < $1.key }.map { "\($0.key)=\($0.value)" } + flags.sorted { $0.key < $1.key }.map { "\($0.key)=\($0.value)" }
        return ([app.file, "\(app.epoch)", "\(app.revision)"] + chosen).joined(separator: "|")
    }

    /// Takes over what a denied run wanted to export. Everything else goes back to the start, above all "replace the file".
    func fill(_ params: [String: JSON]) {
        guard !busy else { return }
        (values, flags) = (["format": "pdf"], [:])
        (result, error, question, after) = (nil, nil, nil, nil)
        for (name, value) in params where name != "force" {
            switch value {
            case .string(let text):
                if ["antrag_pdf", "nachweis_pdf", "reference_docx"].contains(name), !app.files.contains(text) { continue }
                values[name] = text
            case .bool(let on): flags[name] = on
            default: break
            }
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

    func optionStamp() -> String {
        var params: [String: JSON] = flags.mapValues(JSON.bool)
        for (name, value) in values { params[name] = .string(value) }
        return (try? app.core.run("checkOptions", ["action": .string(key), "params": .object(params)] as JSON)) ?? ""
    }

    func run(confirmed: Bool = false) async {
        guard !busy else { return }
        busy = true
        defer { busy = false }
        readProfile()
        await preset?.value
        (error, question) = (nil, nil)
        let epoch = app.epoch, file = needsFile ? app.file : ""
        if values["kammer"] == "" { error = app.noChamber; result = nil; return }
        if needsFile, file.isEmpty { error = "Wähle zuerst oben in der Leiste die Datei."; result = nil; return }
        var params: [String: JSON] = flags.mapValues(JSON.bool)
        let own = key == "wirtschaftlichkeit" ? Set((Self.fields[values["sub"] ?? ""] ?? []) + ["sub"]) : nil
        for (name, value) in values where own?.contains(name) ?? true { params[name] = .string(value) }
        if needsFile { params["file"] = .string(file) }
        do {
            guard await app.flush() else { throw CoreError("Ein Text ist noch nicht gespeichert.") }
            if key == "export", !confirmed {
                question = try app.core.run("exportQuestion", ["progress": app.progress, "file": .string(file), "text": .string(await app.text(file)),
                                                              "current": await app.checkState(file), "context": await app.checkContext()] as JSON)
                if question != nil { result = nil; return }
            }
            let checkedOptions: String = try app.core.run("checkOptions", ["action": .string(key), "params": .object(params)] as JSON)
            var context = await app.checkContext()
            if case .object(var fields) = context {
                fields["options"] = .string(checkedOptions)
                context = .object(fields)
            }
            guard epoch == app.epoch else { return }
            let raw: JSON = try await app.api.post("/api/script", ["action": .string(key), "params": .object(params)] as JSON)
            guard epoch == app.epoch else { return }      // the project changed meanwhile
            let shown: CheckResult = try app.core.run("result", ["ergebnis": raw, "datei": .string(file), "stand": .string(app.info.skill_version ?? "")] as JSON)
            (result, resultFile, after) = (shown, file, nil)
            app.revision += 1
            if !file.isEmpty { app.markers[file] = Dictionary(uniqueKeysWithValues: shown.marken.compactMap { k, v in Int(k).map { ($0, v) } }) }
            if ["check_antrag", "check_doc"].contains(key), case .array = raw["report"]["befunde"] {
                let outcome: AfterRun = try app.core.run("afterRun", ["progress": app.progress, "action": .string(key), "file": .string(file),
                                                                      "result": raw, "context": context] as JSON)
                after = outcome
                await app.keep(outcome.progress)
            }
            if key == "export", shown.zustand == "ok" { try await app.reloadFiles(); app.say("Export geschrieben") }
        } catch { (self.error, result) = (error.localizedDescription, nil) }
        await app.reloadHistoryCount()
    }
}
