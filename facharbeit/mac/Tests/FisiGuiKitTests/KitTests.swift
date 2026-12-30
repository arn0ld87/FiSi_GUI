import Foundation
import Testing
@testable import FisiGuiKit

/// facharbeit/mac
private let repo = URL(fileURLWithPath: #filePath).deletingLastPathComponent().deletingLastPathComponent().deletingLastPathComponent()
private let facharbeit = repo.deletingLastPathComponent()

private func makeCore() throws -> ScriptCore {
    let out = FileManager.default.temporaryDirectory.appending(path: "fisi-core-\(UUID().uuidString).js")
    defer { try? FileManager.default.removeItem(at: out) }
    let make = Process()
    make.executableURL = URL(fileURLWithPath: "/usr/bin/env")
    make.arguments = ["python3", repo.appending(path: "tools/make_core.py").path, out.path]
    try make.run()
    make.waitUntilExit()
    try #require(make.terminationStatus == 0)
    return try ScriptCore(source: String(contentsOf: out, encoding: .utf8))
}

@MainActor @Suite(.serialized) struct CoreTests {
    let core: ScriptCore
    init() throws { core = try makeCore() }

    @Test func progressSurvivesTheRoundTrip() throws {
        let empty: JSON = try core.run("cleanProgress")
        let changed: JSON = try core.run("change", ["progress": empty, "art": "schritt", "id": "genehmigt"] as JSON)
        #expect(changed["schritte"]["genehmigt"] == .bool(true))
        let back: JSON = try core.run("change", ["progress": changed, "art": "schritt", "id": "genehmigt", "an": false] as JSON)
        #expect(back == empty)
    }

    @Test func aNullAnswerIsNil() throws {
        let kind: String? = try core.run("checkFor", ["path": "projektakte.md", "rollen": [:]] as JSON)
        #expect(kind == nil)
    }

    @Test func errorsCarryTheirMessage() {
        #expect(throws: CoreError.self) { try core.run("calcRequest", ["art": "strom", "felder": ["watt": "viel"]] as JSON, as: CalcRequest.self) }
    }

    @Test func aDeniedExportArrivesWithItsSettings() throws {
        let json = #"{"kind":"result","text":"","denials":["Bash"],"denied_export":{"file":"doku.md","params":{"toc":"0","lof":true}}}"#
        let event = try JSONDecoder().decode(RunEvent.self, from: Data(json.utf8))
        #expect(event.denied_export?.file == "doku.md")
        #expect(event.denied_export?.params == ["toc": "0", "lof": true])
        #expect(try JSONDecoder().decode(RunEvent.self, from: Data(#"{"kind":"result"}"#.utf8)).denied_export == nil)
    }

    @Test func theStateOfAnExportArrives() throws {
        let state: JSON = ["datei": "doku.pdf", "stand": "veraltet", "titel": "Veraltet", "sub": "Seit dem Export geändert: plan.png.", "zeit": "2026-12-28T10:00:00+01:00",
                           "quelle": "doku.md", "bereiche": [["teil": "Hauptteil", "ab": 1, "bis": 12], ["teil": "Kundendokumentation", "ab": 13, "bis": 13]]]
        let plan: ExportPlan = try core.run("exportPlan", ["ziel": "doku.pdf", "teile": [["teil": "Deckblatt", "zustand": "dabei", "text": "Quelle"]], "stand": state] as JSON)
        #expect(plan.stand?.titel == "Veraltet: doku.pdf")
        #expect(plan.stand?.bereiche.map(\.wert) == ["Seite 1 bis 12", "Seite 13"])
        let empty: ExportPlan = try core.run("exportPlan", ["ziel": "doku.pdf", "teile": [], "stand": ["datei": "doku.pdf", "stand": "fehlt", "titel": "", "sub": ""]] as JSON)
        #expect(empty.stand == nil)
    }

    @Test func aFailedAnswerComesBackAndNothingIsSentTwice() {
        var draft = ReplyDraft()
        #expect(draft.take() == nil)
        draft.text = " Weil PBS inkrementell sichert. "
        #expect(draft.take() == "Weil PBS inkrementell sichert.")
        #expect(draft.text.isEmpty && draft.phase == .running)
        draft.text = "Noch etwas"
        #expect(draft.take() == nil)                        // a second click while the run is on
        #expect(draft.take(instead: "Auswertung") == nil)
        draft.finish(failed: true)
        #expect(draft.text == "Noch etwas" && draft.phase == .failed)      // typed meanwhile: not overwritten
        #expect(draft.take() == "Noch etwas")
        draft.finish(failed: true)
        #expect(draft.text == "Noch etwas")
    }

    @Test func anEvaluationClosesTheRoundAndLeavesTheDraft() {
        var draft = ReplyDraft()
        draft.text = "halber Satz"
        #expect(draft.take(closes: true, instead: "Auswertung") == "Auswertung")
        draft.finish(failed: false)
        #expect(draft.phase == .closed && draft.text == "halber Satz")
        draft.begin()
        draft.finish(failed: false)
        #expect(draft.phase == .open)
        for text in ["Auswertung", " auswertung. ", "Zeit um", "Bitte auswerten!"] { #expect(ReplyDraft.endsRound(text), "\(text)") }
        #expect(!ReplyDraft.endsRound("Die Auswertung der Logs macht Checkmk."))
    }

    @Test func aComparisonShowsOnlyWhatDiffers() {
        let lines = DiffLine.compare(theirs: "a\nb\nc\nd\ne", mine: "a\nb\nc\nneu\ne")
        #expect(lines == [DiffLine(.gap, "2 gleiche Zeilen"), DiffLine(.same, "c"), DiffLine(.theirs, "d"), DiffLine(.mine, "neu"), DiffLine(.same, "e")])
        #expect(DiffLine.compare(theirs: "", mine: "x") == [DiffLine(.mine, "x")])
        #expect(DiffLine.compare(theirs: "x", mine: "x") == [DiffLine(.gap, "1 gleiche Zeile")])
    }

    @Test func calculatorReadsGermanNumbers() throws {
        let r: CalcRequest = try core.run("calcRequest", ["art": "amort", "felder": ["investition": "3.710", "einsparung": "385,50", "periode": "Monat"]] as JSON)
        #expect(r.params["investition"] == "3710")
        #expect(r.params["einsparung"] == "385,5")
    }

    @Test func factsKeepWhatOthersWrote() throws {
        let akte = "## Rahmen\n\n| Feld | Wert | Status |\n|---|---|---|\n| Zuständige Stelle | IHK zu Leipzig | BELEGT |\n"
        let text: String = try core.run("facts", ["akte": .string(akte), "neu": false, "werte": ["kammer": "IHK zu Leipzig", "thema": "Neu"],
                                                  "gezeigt": ["kammer": "IHK zu Leipzig", "thema": ""]] as JSON)
        #expect(text.contains("| IHK zu Leipzig | BELEGT |"))
        #expect(text.contains("| Titel / Thema | Neu | ANGABE |"))
    }

    private static let profiles: JSON = ["standard": ["beruf": "fisi"], "berufe": [["key": "fisi", "kurz": "FISI", "name": "Fachinformatiker/-in Fachrichtung Systemintegration"]],
        "kammern": [["key": "leipzig", "name": "IHK zu Leipzig", "suchwoerter": ["leipzig"]], ["key": "essen", "name": "IHK zu Essen", "suchwoerter": ["essen"]], ["key": "allgemein", "name": "ohne Kammerprofil"]]]
    private func akte(_ key: String, _ name: String) -> JSON {
        .string("## Rahmen\n\n| Feld | Wert | Status |\n|---|---|---|\n| Zuständige Stelle | \(name) | ANGABE |\n| Kammerprofil | \(key) | ANGABE |\n")
    }

    /// A name in the project file is no choice; only the key the learner has set counts.
    @Test func theChamberIsNeverGuessed() throws {
        let named: JSON = try core.run("profile", ["profiles": Self.profiles, "akte": akte("", "IHK zu Leipzig")] as JSON)
        #expect(named["kammer"] == "")
        let chosen: JSON = try core.run("profile", ["profiles": Self.profiles, "akte": akte("essen", "IHK zu Leipzig")] as JSON)
        #expect(chosen["kammer"] == "essen")
        let note: ChamberNotice? = try core.run("choiceNotice", ["profiles": Self.profiles, "akte": ["kammer": "IHK zu Leipzig", "kammerprofil": "essen"], "key": "essen"] as JSON)
        #expect(note?.text.contains("IHK zu Leipzig") == true)
    }

    @Test func aRunNeedsTheChamberAndNamesIt() throws {
        let prompts: JSON = ["commands": ["ihk": "Prüfe: $ARGUMENTS", "style": "Sprache: $ARGUMENTS"], "rollen": [:], "ausschuss": [:], "ohne_kammer": ["style"]]
        #expect(throws: CoreError.self) { try core.run("startRun", ["prompts": prompts, "request": ["mode": "ihk", "file": "a.md", "request": "", "kammer": ""]] as JSON, as: JSON.self) }
        let run: JSON = try core.run("startRun", ["prompts": prompts, "request": ["mode": "ihk", "file": "a.md", "request": "", "kammer": "essen"]] as JSON)
        #expect(run["prompt"].string?.contains("Kammerprofil: essen") == true)
        let style: JSON = try core.run("startRun", ["prompts": prompts, "request": ["mode": "style", "file": "a.md", "request": "", "kammer": ""]] as JSON)
        #expect(style["prompt"].string?.isEmpty == false)
    }
}

@MainActor @Suite struct AddressTests {
    @Test func readsTheStartLine() {
        let a = LocalServer.address(in: "FISI-GUI läuft: http://127.0.0.1:8765/#t=ab-C_1\n")
        #expect(a?.base.absoluteString == "http://127.0.0.1:8765")
        #expect(a?.token == "ab-C_1")
        #expect(LocalServer.address(in: "http://evil.example/#t=x") == nil)
    }
}

@Suite struct CommandTests {
    @Test func aBackgroundProcessDoesNotHoldTheOutput() async {
        let start = Date.now
        let out = await LocalServer.output(of: URL(fileURLWithPath: "/bin/sh"), ["-c", "sleep 6 & printf hallo"], seconds: 5)
        #expect(out == "hallo")
        #expect(Date.now.timeIntervalSince(start) < 3)
    }
    @Test func theTimeLimitHolds() async {
        let start = Date.now
        #expect(await LocalServer.output(of: URL(fileURLWithPath: "/bin/sleep"), ["6"], seconds: 0.3) == nil)
        #expect(Date.now.timeIntervalSince(start) < 3)
    }
}

/// What a learner reads on a Mac without a usable Python.
@Suite struct PythonTests {
    private func message(_ path: String) async -> String {
        do { return try await LocalServer.python(in: path).path } catch { return error.localizedDescription }
    }
    @Test func aMissingPythonIsNamed() async {
        let text = await message("/nowhere")
        #expect(text.contains("Python 3 fehlt") && text.contains("Web-Version"))
    }
    @Test func anOldPythonIsNamedAndANewOneLaterInThePathIsTaken() async throws {
        let folder = FileManager.default.temporaryDirectory.appending(path: "fisi-python-\(UUID().uuidString)")
        defer { try? FileManager.default.removeItem(at: folder) }
        for (name, code) in [("old", 1), ("new", 0)] {
            let bin = folder.appending(path: name)
            try FileManager.default.createDirectory(at: bin, withIntermediateDirectories: true)
            try Data("#!/bin/sh\nexit \(code)\n".utf8).write(to: bin.appending(path: "python3"))
            try FileManager.default.setAttributes([.posixPermissions: 0o755], ofItemAtPath: bin.appending(path: "python3").path)
        }
        #expect(await message("\(folder.path)/old").contains("zu alt"))
        #expect(await message("\(folder.path)/old:\(folder.path)/new") == "\(folder.path)/new/python3")
    }
}

/// The real server on an empty folder: start, save, conflict, plan, check, stop.
@MainActor @Suite(.serialized) struct ServerTests {
    /// Two versions of one file: both can be kept, and nothing is replaced that the learner has not seen (#232).
    @Test func aConflictShowsBothVersionsAndKeepsThem() async throws {
        let project = FileManager.default.temporaryDirectory.appending(path: "fisi-kit-\(UUID().uuidString)")
        defer { try? FileManager.default.removeItem(at: project) }
        let server = LocalServer()
        let api = API(try await server.start(root: facharbeit, project: project) {})
        defer { server.stopNow() }
        _ = try await api.state()
        let url = project.appending(path: "doku.md")
        func disk(_ name: String = "doku.md") -> String { (try? String(contentsOf: project.appending(path: name), encoding: .utf8)) ?? "" }
        func other(_ text: String) throws { try Data(text.utf8).write(to: url) }

        let made = try await api.create("doku.md", "eins\n")
        var text = "eins\nmeins\n"
        let saver = DocumentSaver(path: "doku.md", version: made.version, api: api, delay: .seconds(60)) { text } onSave: {}

        try other("fremd\n")
        #expect(await saver.flush())                        // nothing typed: no conflict, nothing written
        #expect(saver.conflict == nil && disk() == "fremd\n")

        saver.touch()
        #expect(await !saver.flush())
        #expect(saver.conflict?.theirs?.text == "fremd\n" && saver.conflict?.mine == text)
        #expect(saver.conflict?.lines.contains(DiffLine(.theirs, "fremd")) == true)
        #expect(disk() == "fremd\n")
        #expect(try await saver.keepCopy(.theirs) == "doku-dateistand.md")
        #expect(try await saver.keepCopy(.mine) == "doku-mein-text.md")
        #expect(try await saver.keepCopy(.mine) == "doku-mein-text-2.md")       // never replaces a copy
        #expect(disk("doku-dateistand.md") == "fremd\n" && disk("doku-mein-text.md") == text)

        try other("noch einmal fremd\n")                   // changed while the learner was choosing
        await saver.keepMine()
        #expect(disk() == "noch einmal fremd\n" && saver.conflict?.theirs?.text == "noch einmal fremd\n")
        await saver.keepMine()
        #expect(disk() == text && saver.conflict == nil && saver.isClean)

        text = "gleich\n"
        try other("gleich\n")
        saver.touch()
        #expect(await saver.flush())                        // the same text on both sides is no conflict
        #expect(saver.conflict == nil && saver.isClean)

        text = "weiter\n"
        try FileManager.default.removeItem(at: url)
        saver.touch()
        #expect(await !saver.flush())
        #expect(saver.conflict != nil && saver.conflict?.theirs == nil)
        await saver.keepMine()
        #expect(disk() == "weiter\n" && saver.isClean)
    }

    @Test func wholeWay() async throws {
        let project = FileManager.default.temporaryDirectory.appending(path: "fisi-kit-\(UUID().uuidString)")
        defer { try? FileManager.default.removeItem(at: project) }
        let server = LocalServer()
        let api = API(try await server.start(root: facharbeit, project: project) {})
        defer { server.stopNow() }
        let core = try makeCore()

        let raw = try await api.state()
        let info: Info = try core.run("offered", raw)
        #expect(info.phases.map(\.key) == ["antrag", "doku", "pruefen", "abgabe", "fachgespraech"])

        try await api.create("projektantrag.md", "# Projektantrag\n\n[[OFFEN: Titel]]\n")
        await #expect(throws: APIError.self) { try await api.create("projektantrag.md", "x") }

        let file = try await api.open("projektantrag.md"), text = file.text
        try Data("fremd\n".utf8).write(to: project.appending(path: "projektantrag.md"))
        do { try await api.save("projektantrag.md", "meins\n", version: file.version); Issue.record("a change by someone else was overwritten") }
        catch let error as APIError {
            #expect(error.code == "changed")
            try await api.save("projektantrag.md", text, version: error.version)
        }

        await #expect(throws: APIError.self) { let _: JSON = try await api.post("/api/script", ["action": "check_antrag", "params": ["file": "projektantrag.md"]] as JSON) }
        let result: JSON = try await api.post("/api/script", ["action": "check_antrag", "params": ["file": "projektantrag.md", "kammer": "leipzig"]] as JSON)

        // The catalogue of one chamber is shown to its own learners only.
        let data: JSON = try await api.get("/api/antrag")
        func form(_ kammer: String) throws -> AntragForm {
            try core.run("antragFields", ["data": data, "profiles": try JSON(info.profiles), "profil": ["beruf": "fisi", "kammer": .string(kammer)]] as JSON)
        }
        #expect(try form("leipzig").felder.contains { !$0.beanstandungen.isEmpty })
        for k in info.profiles.kammern where k.key != "leipzig" { #expect(try form(k.key).felder.allSatisfy { $0.beanstandungen.isEmpty }) }
        let context: JSON = try core.run("checkContext", ["profiles": try JSON(info.profiles), "akte": ""] as JSON)
        let current: JSON = try await api.get("/api/source", ["path": "projektantrag.md"])
        let after: AfterRun = try core.run("afterRun", ["progress": try await api.progress(), "action": "check_antrag", "file": "projektantrag.md",
                                                        "result": result, "context": context] as JSON)
        #expect((after.aufgaben ?? 0) > 0)
        try await api.saveProgress(after.progress)

        let guide: JSON = try await api.get("/api/guide")
        let files = try await api.files()
        let view: Overview = try core.run("overview", ["progress": try await api.progress(), "guide": guide, "files": try JSON(files),
                                                       "phases": try JSON(info.phases), "texts": ["projektantrag.md": .string(text)], "states": ["projektantrag.md": current], "context": context] as JSON)
        #expect(view.lauf("antrag")?.geaendert == false)
        #expect(view.etappen.count == 5)
        let shown: CheckResult = try core.run("result", ["ergebnis": result, "datei": "projektantrag.md"] as JSON)
        // The note names the rules of the run, not the version installed now.
        #expect(shown.vermerk.contains { $0.label == "Regelstand" && $0.wert.wholeMatch(of: /\d{4}-\d\d-\d\d, [0-9a-f]{16}/) != nil })
        #expect(!shown.befunde.isEmpty || !shown.phasen.isEmpty || shown.zustand == "none")

        server.stopNow()
        #expect(!server.isRunning)
    }
}
