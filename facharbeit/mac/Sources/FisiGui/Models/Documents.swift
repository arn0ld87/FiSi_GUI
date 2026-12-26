import FisiGuiKit
import Foundation
import Observation

/// "Schreiben": the open file, its saver and the findings of the unsaved text.
@Observable final class EditorModel {
    private unowned let app: AppModel
    private(set) var path = ""
    var text = "" { didSet { if text != oldValue, !loading { saver?.touch(); scheduleCheck() } } }
    /// "" = no check.
    var action = "" { didSet { if action != oldValue { scheduleCheck(after: .zero) } } }
    private(set) var saver: DocumentSaver?
    private(set) var draft: Draft?
    private(set) var checking = false
    private(set) var error: String?
    var jump: Int?
    private var loading = false
    private var opening = 0
    private var check: Task<Void, Never>?

    init(app: AppModel) { self.app = app }

    var files: [String] { app.files(".md", ".txt") }

    func open(_ new: String, line: Int? = nil) async {
        if new == path, saver != nil {
            opening += 1            // a file still being opened must not take over
            error = nil
            await refresh()
            if let line { jump = line }
            return
        }
        await load(new, line: line)
    }

    /// Reads the file again and gives up the own text.
    func reload() async { await load(path, line: nil, discarding: true) }

    private func load(_ new: String, line: Int?, discarding: Bool = false) async {
        opening += 1
        let mine = opening
        error = nil
        do {
            var loaded: TextFile
            repeat {
                if !discarding { guard await flush() else { return } }      // the file before stays open until it is saved
                loaded = try await app.api.open(new)
                guard mine == opening else { return }                       // another file was chosen meanwhile
            } while !discarding && !isClean                                 // typed while the file was read: save that first
            saver?.discard()
            loading = true
            defer { loading = false }
            (path, text, draft) = (new, loaded.text, nil)
            saver = DocumentSaver(path: new, version: loaded.version, api: app.api, delay: .milliseconds(700)) { [unowned self] in text } onSave: { [unowned app] in app.revision += 1 }
            jump = line
            action = (try app.core.run("checkFor", ["path": .string(new), "rollen": app.progress["rollen"]] as JSON) as String?) ?? ""
            scheduleCheck(after: .zero)
        } catch { if mine == opening { self.error = error.localizedDescription } }
    }

    /// Takes over what the guided form, Claude or another program wrote meanwhile, unless there is unsaved text here.
    func refresh() async {
        guard let saver, saver.isClean else { return }
        let known = saver.version
        guard let disk = try? await app.api.open(saver.path), self.saver === saver, saver.isClean,
              saver.version == known, disk.version != known else { return }
        loading = true
        text = disk.text
        loading = false
        saver.reread(disk.version)
        scheduleCheck(after: .zero)
    }

    func create(_ name: String) async -> Bool {
        let file = name.lowercased().hasSuffix(".md") || name.lowercased().hasSuffix(".txt") ? name : "\(name).md"
        do {
            let made = try await app.api.create(file, "").file
            try await app.reloadFiles()
            await open(made)
            return true
        } catch { app.say((error as? APIError)?.code == "exists" ? "„\(file)“ gibt es schon." : error.localizedDescription); return false }
    }

    func flush() async -> Bool { await saver?.flush() ?? true }
    var isClean: Bool { saver?.isClean ?? true }
    func close() {
        opening += 1
        check?.cancel()
        saver?.discard()
        saver = nil
        loading = true
        (path, text, draft, error, action) = ("", "", nil, nil, "")
        loading = false
    }
    func apiChanged() { saver?.use(app.api) }

    private func scheduleCheck(after delay: Duration = .milliseconds(900)) {
        check?.cancel()
        guard !action.isEmpty, !path.isEmpty || loading else { draft = nil; checking = false; return }
        check = Task {
            try? await Task.sleep(for: delay)
            guard !Task.isCancelled, !path.isEmpty else { return }
            checking = true
            let result = await app.check(draft: text, action: action)
            guard !Task.isCancelled else { return }
            checking = false
            draft = result.flatMap { try? app.core.run("draft", ["ergebnis": $0, "text": .string(text)] as JSON) }
        }
    }
}

extension AppModel {
    /// Check of unsaved text; nothing goes to the history.
    func check(draft text: String, action: String) async -> JSON? {
        let p = await profile()
        // Said in the status line, not as a message after every key.
        guard !p.kammer.isEmpty else { return ["stderr": .string(noChamber)] }
        let params: JSON = action == "check_antrag" ? ["beruf": .string(p.beruf), "kammer": .string(p.kammer)] : ["kammer": .string(p.kammer)]
        do { return try await api.post("/api/draft", ["action": .string(action), "text": .string(text), "params": params] as JSON) }
        catch { if !Task.isCancelled { say(error.localizedDescription) }; return nil }
    }
}

/// "Antrag geführt". Never rewrites a file it cannot rewrite without loss; then it offers a new one.
@Observable final class AntragModel {
    private unowned let app: AppModel
    private var data = JSON.null
    private(set) var form: AntragForm?
    private(set) var path = ""
    /// The file the form must not touch, and what it could read from it.
    private(set) var blocked: (path: String, values: [String: AntragValue])?
    var values: [String: AntragValue] = [:]
    var selection: String?
    private(set) var saver: DocumentSaver?
    private(set) var check: AntragCheck?
    private(set) var checking = false
    private(set) var error: String?
    private var beruf = ""
    private var timer: Task<Void, Never>?

    init(app: AppModel) { self.app = app }

    private func read(_ file: String) async throws -> (read: AntragRead, version: String) {
        let disk = try await app.api.open(file)
        return (try app.core.run("antragRead", ["data": data, "text": .string(disk.text)] as JSON), disk.version)
    }

    func load(discarding: Bool = false) async {
        if !discarding { guard await flush() else { return } }
        do {
            let core = app.core!
            data = try await app.api.get("/api/antrag")
            let files = try await app.api.files()
            let main: String = try core.run("antragPath")
            var target = main, found: [String: AntragValue] = try core.run("antragBlank", data)
            var stop: (String, [String: AntragValue])?, version: String?
            if files.contains(main) {
                let (r, v) = try await read(main)
                if r.bekannt >= 3, r.sicher { (found, version) = (r.werte, v) } else { target = "projektantrag-gefuehrt.md"; stop = (main, r.werte) }
            }
            if target != main {
                for own in try core.run("antragOwn", try JSON(files), as: [String].self) {
                    let (r, v) = try await read(own)
                    if r.sicher { (target, found, stop, version) = (own, r.werte, nil, v); break }
                    if own == "projektantrag-gefuehrt.md" { stop = (own, r.werte) }
                }
            }
            let profil = await app.profile()
            beruf = profil.beruf
            if !discarding, !isClean { return await load() }         // typed while the file was read: save that first
            form = try core.run("antragFields", ["data": data, "profiles": try JSON(app.info.profiles), "profil": try JSON(profil)] as JSON)
            saver?.discard()
            (path, values, error, check) = (target, found, nil, nil)
            blocked = stop.map { (path: $0.0, values: $0.1) }
            // No file yet, so no version: the first save has to create it, never to replace one.
            saver = stop == nil ? DocumentSaver(path: target, version: version, api: app.api, delay: .milliseconds(600)) { [unowned self] in try text() } onSave: { [unowned app] in app.revision += 1 } : nil
            if selection == nil { selection = form?.felder.first?.nr }
            if stop == nil { schedule(after: .zero) }
        } catch { self.error = error.localizedDescription }
    }

    /// Throws instead of giving an empty text: that would be saved over the application.
    private func text() throws -> String { try app.core.run("antragText", ["data": data, "werte": try JSON(values)] as JSON) }

    func set(_ nr: String, _ value: AntragValue) {
        guard values[nr] != value else { return }
        values[nr] = value
        saver?.touch()
        schedule(after: .milliseconds(900))
    }

    private func schedule(after delay: Duration) {
        timer?.cancel()
        timer = Task {
            try? await Task.sleep(for: delay)
            guard !Task.isCancelled, let text = try? text() else { return }
            checking = true
            let result = await app.check(draft: text, action: "check_antrag")
            guard !Task.isCancelled else { return }
            checking = false
            check = result.flatMap { try? app.core.run("antragCheck", ["data": data, "werte": try JSON(values), "ergebnis": $0] as JSON) }
        }
    }

    func sum(_ rows: [PlanRow]) -> AntragSum? {
        try? app.core.run("antragSum", ["zeilen": try JSON(rows), "summe": check?.summe.map(JSON.number) ?? .null,
                                        "profiles": try JSON(app.info.profiles), "beruf": .string(beruf)] as JSON)
    }

    /// Goes on in a new file with what the form could read; the old file stays as it is.
    func continueInNewFile() async {
        guard let blocked else { return }
        let own = "projektantrag-gefuehrt.md"
        do {
            let copy: [String: AntragValue] = try app.core.run("antragCopy", ["data": data, "werte": try JSON(blocked.values)] as JSON)
            let text: String = try app.core.run("antragText", ["data": data, "werte": try JSON(copy)] as JSON)
            var name = own
            while true {
                let files = try await app.api.files()
                if files.contains(own) { name = try app.core.run("freeName", ["name": .string(own), "files": try JSON(files)] as JSON) }
                do { try await app.api.create(name, text); break }
                catch let error as APIError where error.code == "exists" { continue }
            }
            app.say("„\(name)“ ist neu angelegt. „\(blocked.path)“ ist unverändert.")
            await app.reloadFilesOrSay()
            await load()
        } catch { app.say("Nicht gespeichert: \(error.localizedDescription)") }
    }

    func reload() async { await load(discarding: true) }
    var isClean: Bool { saver?.isClean ?? true }
    func apiChanged() { saver?.use(app.api) }
    func flush() async -> Bool { await saver?.flush() ?? true }
    func close() { timer?.cancel(); saver?.discard(); saver = nil; form = nil; blocked = nil; values = [:]; check = nil; error = nil }
}

/// Inputs of the calculators; the numbers always come from the script.
@Observable final class CalcModel {
    enum Kind: String, CaseIterable, Identifiable {
        case amort, kosten, nwa, strom
        var id: String { rawValue }
        var title: String { ["Amortisation", "Projektkosten", "Nutzwertanalyse", "Stromkosten"][Self.allCases.firstIndex(of: self)!] }
        var sub: String { ["Ab wann rechnet sich das Projekt?", "Posten mit Stunden und Sätzen", "Alternativen nach gewichteten Kriterien", "Betriebskosten im Jahr"][Self.allCases.firstIndex(of: self)!] }
        var file: String { ["amortisation.md", "projektkosten.md", "nutzwertanalyse.md", "stromkosten.md"][Self.allCases.firstIndex(of: self)!] }
        var chart: String { ["Saldo je Periode", "Kosten je Posten", "Nutzwert je Alternative", ""][Self.allCases.firstIndex(of: self)!] }
    }
    struct Posten: Identifiable, Codable, Equatable { var id = UUID(); var name = "", art = "stunden", menge = "1", satz = "0", betrag = "0" }
    struct Kriterium: Identifiable, Codable, Equatable { var id = UUID(); var name = "", gewicht = "0"; var punkte = ["5", "5"] }

    /// A result belongs to its calculator: never show or save it under another one.
    var kind = Kind.amort { didSet { if kind != oldValue { (result, problem, taken) = (nil, nil, nil) } } }
    var fields: [Kind: [String: String]] = [.amort: ["investition": "3710", "einsparung": "385", "laufend": "0", "periode": "Monat"],
                                            .strom: ["watt": "180", "preis": "0,32", "stunden": "8760"]]
    var posten = [Posten(name: "Prüfling", menge: "40", satz: "15"), Posten(name: "Fachgespräche", menge: "4", satz: "55"), Posten(name: "Hardware", art: "betrag", menge: "0", betrag: "1890")]
    var alternativen = ["Alternative A", "Alternative B"]
    var kriterien = [Kriterium(name: "Kosten", gewicht: "40", punkte: ["6", "8"]), Kriterium(name: "Sicherheit", gewicht: "35", punkte: ["9", "6"]), Kriterium(name: "Wartungsaufwand", gewicht: "25", punkte: ["7", "7"])]
    private(set) var result: CalcResult?
    private(set) var problem: String?
    /// A file with the usual name exists: replace it or take the other name.
    var taken: (name: String, suggestion: String, version: String?)?

    /// Everything the current calculation depends on; the view runs again when it changes.
    var input: JSON {
        ["art": .string(kind.rawValue), "felder": (try? JSON(fields[kind] ?? [:])) ?? [:], "posten": (try? JSON(posten)) ?? [],
         "alternativen": (try? JSON(alternativen.enumerated().map { $1.isEmpty ? "Alternative \($0 + 1)" : $1 })) ?? [], "kriterien": (try? JSON(kriterien)) ?? []]
    }

    func run(_ app: AppModel) async {
        try? await Task.sleep(for: .milliseconds(250))
        guard !Task.isCancelled else { return }
        let kind = kind
        do {
            let request: CalcRequest = try app.core.run("calcRequest", input)
            let raw: JSON = try await app.api.post("/api/draft", ["action": "wirtschaftlichkeit", "params": request.params, "text": request.csv.map(JSON.string) ?? .null] as JSON)
            guard !Task.isCancelled, kind == self.kind else { return }
            let shown: CalcResult = try app.core.run("calcResult", ["art": .string(kind.rawValue), "ergebnis": raw] as JSON)
            (result, problem) = shown.fehler == nil ? (shown, nil) : (nil, shown.fehler)
        } catch { if !Task.isCancelled, kind == self.kind { (result, problem) = (nil, error.localizedDescription) } }
    }

    func save(_ app: AppModel, as name: String, replace: Bool = false) async {
        guard let result else { return }
        let text = "\(result.text.trimmingCharacters(in: .whitespacesAndNewlines))\n\n[[QUELLE: Woher stammen die angenommenen Werte?]]\n"
        do {
            let path = try await app.api.save(name, text, version: replace ? taken?.version : nil).file
            taken = nil
            app.say("Gespeichert: \(path)")
            await app.reloadFilesOrSay()
        } catch let error as APIError where error.code == "exists" {
            let other: String? = try? app.core.run("freeName", ["name": .string(name), "files": (try? JSON(try await app.api.files())) ?? []] as JSON)
            taken = (name, other ?? name, error.version)
        } catch { app.say(error.localizedDescription) }
    }
}
