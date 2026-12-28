import AppKit
import FisiGuiKit
import SwiftUI

enum Page: Hashable {
    case plan, phase(String), antrag, write, calc, templates, library, history, setup

    var title: String {
        switch self {
        case .plan: "Fahrplan"
        case .phase: ""
        case .antrag: "Antrag geführt"
        case .write: "Schreiben"
        case .calc: "Rechner"
        case .templates: "Vorlagen"
        case .library: "Nachschlagen"
        case .history: "Verlauf"
        case .setup: "Einrichtung"
        }
    }
    var symbol: String {
        switch self {
        case .plan: "map"
        case .phase: "circle"
        case .antrag: "list.bullet.rectangle"
        case .write: "square.and.pencil"
        case .calc: "function"
        case .templates: "doc.on.doc"
        case .library: "book"
        case .history: "clock"
        case .setup: "gearshape"
        }
    }
    static let material: [Page] = [.antrag, .write, .calc, .templates, .library, .history]
}

enum Tool: Hashable { case steps, action(String), mode(String) }

/// Test and snapshot runs work on a copy in /tmp and leave the settings of the person alone.
enum Launch {
    static let env = ProcessInfo.processInfo.environment
    static let testProject = env["FISI_PROJECT"].flatMap { $0.isEmpty ? nil : URL(fileURLWithPath: $0) }
    static let isTest = testProject != nil
    static let root = env["FISI_ROOT"].map { URL(fileURLWithPath: $0) } ?? Bundle.main.resourceURL!.appending(path: "fisi")
    static let projectKey = "project"
    static var project: URL {
        if let testProject { return testProject }
        if let path = UserDefaults.standard.string(forKey: projectKey) { return URL(fileURLWithPath: path) }
        return URL.documentsDirectory.appending(path: "FISI-Projekt")
    }
}

@Observable final class AppModel {
    enum Boot: Equatable { case starting, failed(String), ready }

    private(set) var boot = Boot.starting
    private(set) var info: Info!
    private(set) var core: ScriptCore!
    private(set) var api: API!
    let server = LocalServer()

    private(set) var files: [String] = []
    private(set) var file = ""
    private(set) var page = Page.plan
    var tools: [String: Tool] = [:]
    var showsInspector = false
    /// Line the preview scrolls to.
    var target: (file: String, line: Int)?
    var scrollTarget: String?
    private(set) var toast: String?

    private(set) var guide = JSON.null
    private(set) var progress = JSON.null
    private(set) var overview: Overview?
    /// The start questions; a field name puts the cursor there.
    var intake: String?
    /// Raised when the project changes: whatever was started before belongs to the old one.
    private(set) var epoch = 0
    /// Raised when a file may have a new content: the preview reads it again.
    var revision = 0
    private(set) var historyCount = 0
    var markers: [String: [Int: Weight]] = [:]

    var forms: [String: CheckForm] = [:]
    var talks: [String: Conversation] = [:]
    var activeTalk: Conversation?
    private(set) var editor: EditorModel!
    private(set) var antrag: AntragModel!
    var calc = CalcModel()
    var claude: ClaudeStatus?
    var template = "projektakte.md"
    var reading = "references:ihk-anforderungen.md"

    private var preselected = ""
    private var saving: Task<Void, Never>?
    private var toastTask: Task<Void, Never>?

    // MARK: Start and project

    func start() async {
        boot = .starting
        do {
            if core == nil {
                guard let url = Bundle.main.url(forResource: "core", withExtension: "js") else { throw CoreError("Der App fehlt eine Datei (core.js). Installiere sie neu.") }
                core = try ScriptCore(source: String(contentsOf: url, encoding: .utf8))
            }
            var project = Launch.project
            if !Launch.isTest, UserDefaults.standard.string(forKey: Launch.projectKey) != nil,
               !FileManager.default.fileExists(atPath: project.path) {
                // Never create an empty folder where the project used to be, e.g. on a disk that is not connected.
                guard let other = chooseFolder("Der Projektordner „\(project.lastPathComponent)“ ist nicht da. Wähle ihn neu.") else {
                    throw CoreError("Der Projektordner fehlt: \(project.path). Schließ die Festplatte an oder wähle einen anderen Ordner.")
                }
                project = other
                UserDefaults.standard.set(project.path, forKey: Launch.projectKey)
            }
            api = API(try await server.start(root: Launch.root, project: project) { [weak self] in
                self?.boot = .failed("Der lokale Server wurde beendet. Deine Dateien sind unverändert.")
            })
            info = try core.run("offered", try await api.state())
            guide = try await api.get("/api/guide")
            editor = editor ?? EditorModel(app: self)
            antrag = antrag ?? AntragModel(app: self)
            editor.apiChanged()
            antrag.apiChanged()
            try await loadProject()
            boot = .ready
            Task { await checkClaude() }
        } catch { boot = .failed(error.localizedDescription) }
    }

    private func loadProject() async throws {
        progress = try core.run("cleanProgress", try await api.progress())
        try await reloadFiles()
        await reloadHistoryCount()
    }

    func chooseFolder(_ message: String) -> URL? {
        let panel = NSOpenPanel()
        panel.canChooseDirectories = true
        panel.canChooseFiles = false
        panel.canCreateDirectories = true
        panel.message = message
        panel.prompt = "Ordner übernehmen"
        return panel.runModal() == .OK ? panel.url : nil
    }

    func pickProject() {
        guard let url = chooseFolder("Der Ordner mit Deinem Antrag und Deiner Dokumentation.") else { return }
        Task { await switchProject(to: url) }
    }

    @discardableResult func switchProject(to url: URL) async -> Bool {
        guard activeTalk == nil else { say("Es läuft noch eine Anfrage an Claude. Brich sie ab oder warte, bis sie fertig ist."); return false }
        guard await flush() else { say("Der Ordner bleibt: Ein Text ist noch nicht gespeichert."); return false }
        do {
            info = try core.run("offered", try await api.setProject(url.path))
            if !Launch.isTest { UserDefaults.standard.set(info.project_dir, forKey: Launch.projectKey) }
            epoch += 1
            (file, preselected, intake, target) = ("", "", nil, nil)
            (forms, talks, markers) = ([:], [:], [:])
            editor.close(); antrag.close()
            try await loadProject()
            say("Projektordner gewechselt")
            return true
        } catch { say(error.localizedDescription); return false }
    }

    /// Writes what is still unsaved. False: something could not be saved.
    func flush() async -> Bool {
        guard boot == .ready else { return (editor?.isClean ?? true) && (antrag?.isClean ?? true) }     // no server, nothing can be written
        let a = await editor.flush(), b = await antrag.flush()
        await saving?.value
        return a && b
    }

    // MARK: Files

    func reloadFiles() async throws {
        let list = try await api.files()
        files = list
        if !list.contains(file) { file = "" }
        revision += 1
        await editor.refresh()
        try await refresh()
    }

    func reloadFilesOrSay() async { do { try await reloadFiles() } catch { say(error.localizedDescription) } }

    func pick(_ path: String) { file = path; preselected = "" }
    func files(_ suffixes: String...) -> [String] { files.filter { f in suffixes.contains { f.lowercased().hasSuffix($0) } } }

    /// Text for the plan; a file without readable text counts as empty.
    func text(_ path: String) async -> String {
        guard files.contains(path) else { return "" }
        return (try? await api.get("/api/source", ["path": path, "text": "1"]) as JSON)?["text"].string ?? ""
    }

    func checkState(_ path: String) async -> JSON {
        guard let state: JSON = try? await api.get("/api/source", ["path": path]),
              case .object(var fields) = state else { return .null }
        var stamps: [String: JSON] = [:]
        for action in ["check_antrag", "check_doc"] {
            if let form = forms[action], form.resultFile == path {
                let stamp = form.optionStamp()
                stamps[action] = .string(stamp)
            }
        }
        fields["optionStamps"] = .object(stamps)
        return .object(fields)
    }

    func checkContext() async -> JSON {
        do {
            let currentFiles = try await api.files()
            var akte: JSON = .object(["text": .string("")])
            if currentFiles.contains("projektakte.md") {
                akte = try await api.get("/api/source", ["path": "projektakte.md", "text": "1"])
            }
            return try core.run("checkContext", ["profiles": try JSON(info.profiles), "akte": akte["text"]] as JSON)
        } catch { return .null }
    }

    func show(_ file: String, line: Int) {
        self.file = file
        target = (file, line)
        showsInspector = true
    }

    // MARK: Plan

    func refresh() async throws {
        var paths: Set<String> = ["projektakte.md"]
        for role in ["antrag", "doku"] { if let f = progress["laeufe"][role]["datei"].string { paths.insert(f) } }
        if case .array(let list) = progress["ki"] { for b in list { if let f = b["datei"].string { paths.insert(f) } } }
        let started = epoch
        var texts: [String: JSON] = [:], states: [String: JSON] = [:]
        for path in paths { texts[path] = .string(await text(path)) }
        for role in ["antrag", "doku"] {
            if let path = progress["laeufe"][role]["datei"].string { states[path] = await checkState(path) }
        }
        let context = await checkContext()
        guard started == epoch else { return }
        overview = try core.run("overview", ["progress": progress, "guide": guide, "files": try JSON(files),
                                             "phases": try JSON(info.phases), "texts": .object(texts), "profiles": try JSON(info.profiles),
                                             "states": .object(states), "context": context] as JSON)
    }

    /// Keeps the progress and writes it; saves run one after another.
    func keep(_ new: JSON) async {
        progress = new
        let before = saving, api = api!
        let task = Task { await before?.value; do { try await api.saveProgress(new) } catch { say(error.localizedDescription) } }
        saving = task
        do { try await refresh() } catch { say(error.localizedDescription) }
        await task.value
    }

    func change(_ art: String, id: String = "", wert: String = "", an: Bool = true) async {
        do { await keep(try core.run("change", ["progress": progress, "art": .string(art), "id": .string(id), "wert": .string(wert), "an": .bool(an)] as JSON)) }
        catch { say(error.localizedDescription) }
    }

    /// Writes the answers of the start questions into the project record; only what was shown and changed.
    func saveFacts(_ values: [String: String], shown: [String: String]) async throws {
        let akte = "projektakte.md"
        guard await editor.flush() else { throw CoreError("Ein Text ist noch nicht gespeichert.") }
        let isNew = !(try await api.files()).contains(akte)
        struct Doc: Decodable { let text: String }
        let old = isNew ? nil : try await api.open(akte)
        let before = if let old { old.text } else { (try await api.get("/api/library/doc", ["kind": "templates", "name": akte]) as Doc).text }
        let after: String = try core.run("facts", ["akte": .string(before), "neu": .bool(isNew), "werte": try JSON(values), "gezeigt": try JSON(shown)] as JSON)
        if isNew || after != before { try await api.save(akte, after, version: old?.version) }
        if editor.path == akte { await editor.reload() }
        try await reloadFiles()
        await change("gestartet")
    }

    func perform(_ step: Overview.Step, in phase: String) async {
        let goal = step.ziel
        switch goal.art {
        case "angaben": intake = goal.feld ?? ""; await go(.plan)
        case "bestaetigen": await change("schritt", id: goal.id ?? step.id)
        case "vorlage": template = goal.name ?? template; await go(.templates)
        case "pruefung":
            let role = goal.rolle ?? "doku"
            if let f = overview?.rollen[role], files.contains(f) { pick(f) }
            await open(.action(role == "antrag" ? "check_antrag" : "check_doc"))
        default:
            let target = switch goal.art {
            case "rolle": "rolle"
            case "aufgabe": "aufgabe-\(goal.id ?? "")"
            case "checkliste": "checkliste"
            default: "abgleich"
            }
            await go(.phase(goal.art == "checkliste" ? goal.phase ?? phase : goal.art == "abgleich" ? "pruefen" : phase), tool: .steps)
            scrollTarget = target
        }
    }

    // MARK: Navigation

    func go(_ new: Page, tool: Tool? = nil) async {
        if case .phase(let key) = new, let tool { tools[key] = tool }
        guard new != page else { return }
        // Unsaved text is written before another view reads the files; a failure keeps the view with its message.
        guard await flush() else { return }
        if new != .plan { intake = nil }
        page = new
        if case .phase(let key) = new { preselect(key) }
        if [.plan, .write, .antrag].contains(new) || phase != nil { await reloadFilesOrSay() }
    }

    /// Opens a check or a mode in the current phase, or in the first one that offers it.
    func open(_ tool: Tool) async {
        func offers(_ p: Info.Phase) -> Bool {
            switch tool { case .steps: true; case .action(let k): p.actions.contains(k); case .mode(let k): p.modes.contains(k) }
        }
        let current = info.phases.first { page == .phase($0.key) }
        guard let phase = current.flatMap({ offers($0) ? $0 : nil }) ?? info.phases.first(where: offers) else { return }
        await go(.phase(phase.key), tool: tool)
    }

    /// From a run whose export was denied to the local export, with the same file and settings.
    func exportLocally(_ export: DeniedExport) async {
        let form = forms["export"] ?? CheckForm("export", app: self)
        forms["export"] = form
        form.fill(export.params)
        await open(.action("export"))
        if files.contains(export.file) { pick(export.file) }      // after opening: a phase may choose another file
    }

    private func preselect(_ phase: String) {
        let choice: String? = try? core.run("fileForPhase", ["phase": .string(phase), "rollen": progress["rollen"], "files": (try? JSON(files)) ?? [],
                                                             "manual": false, "auto": .bool(!file.isEmpty && file == preselected)] as JSON)
        guard let choice else { return }
        file = choice
        preselected = choice
    }

    var title: String { phase?.label ?? page.title }
    var phase: Info.Phase? { if case .phase(let key) = page { info.phases.first { $0.key == key } } else { nil } }

    // MARK: Small things

    func announce(_ text: String) { AccessibilityNotification.Announcement(text).post() }

    func say(_ text: String) {
        toast = text
        announce(text)
        toastTask?.cancel()
        toastTask = Task { try? await Task.sleep(for: .seconds(4)); if !Task.isCancelled { toast = nil } }
    }

    func copy(_ text: String, _ done: String) {
        NSPasteboard.general.clearContents()
        NSPasteboard.general.setString(text, forType: .string)
        say(done)
    }

    func reloadHistoryCount() async {
        struct List: Decodable { let entries: [HistorySummary] }
        historyCount = (try? await api.get("/api/history") as List)?.entries.count ?? 0
    }

    func checkClaude() async {
        guard info.claude != nil else { return }
        claude = nil
        do { claude = try await api.get("/api/claude/status") }
        catch { claude = ClaudeStatus(connected: false, reason: error.localizedDescription) }
    }

    /// What to say when a check or a run needs the chamber and none is set.
    var noChamber: String { (try? core.run("noChamber")) ?? "Lege zuerst Deine Kammer fest." }
    func chamberName(_ key: String) -> String { (try? core.run("chamberName", ["profiles": try JSON(info.profiles), "key": .string(key)] as JSON)) ?? "" }

    /// Profession and chamber of the project file for the checks; "" where it says nothing.
    func profile() async -> Info.Profil {
        do {
            let akte: String
            if try await api.files().contains("projektakte.md") {
                akte = try await api.open("projektakte.md").text
            } else { akte = "" }
            return try core.run("profile", ["profiles": try JSON(info.profiles), "akte": .string(akte)] as JSON)
        } catch { return Info.Profil(beruf: "unbekannt", kammer: "") }
    }

    /// Length of the documentation as the project's chamber asks for it, with the chamber's name; "" when unknown.
    func pageRule(_ own: Info.Profil) async -> String {
        return (try? core.run("pageRule", ["profiles": try JSON(info.profiles), "profile": try JSON(own)] as JSON)) ?? ""
    }
}
