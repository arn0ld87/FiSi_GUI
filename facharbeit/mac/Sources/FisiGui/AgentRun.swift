import AppKit
import FisiGuiKit

/// Runs without a person, on a copy of a project in FISI_PROJECT only:
///   --selftest           real functions of the app, PASS or FAIL per line, exit code 0 or 1
///   APP_SNAPSHOT=<dir>   one PNG per page (APP_SNAPSHOT_PAGES=plan,write limits them)
enum AgentRun {
    static var exitCode: Int32 = 0
    private static var failures = 0
    private static var asked = false

    static func startIfRequested(_ app: AppModel) {
        let test = CommandLine.arguments.contains("--selftest"), shots = Launch.env["APP_SNAPSHOT"]
        guard test || shots != nil else { return }
        setvbuf(stdout, nil, _IOLBF, 0)
        Task {
            if !Launch.isTest { print("REFUSED: set FISI_PROJECT to a copy of a project"); exitCode = 1 }
            else if app.boot != .ready {
                print("FAIL start: \(app.boot)")
                exitCode = 1
                if let shots { try? await Task.sleep(for: .seconds(0.7)); capture("\(shots)/no-start.png") }
            }
            else if let shots { await snapshots(app, to: shots) }
            else { await selfTest(app); exitCode = failures == 0 ? 0 : 1; print(failures == 0 ? "SELFTEST PASS" : "SELFTEST FAIL \(failures)") }
            // Not from this task: terminate waits for applicationShouldTerminate, which needs the main actor.
            RunLoop.main.perform { MainActor.assumeIsolated { NSApp.terminate(nil) } }
        }
        // A run that hangs must not wait for a person.
        DispatchQueue.global().asyncAfter(deadline: .now() + 90) { print("FAIL: no end after 90 seconds"); exit(2) }
    }

    private static func check(_ name: String, _ ok: Bool, _ detail: String = "") {
        if !ok { failures += 1 }
        print(ok ? "PASS \(name)" : "FAIL \(name) \(detail)")
    }

    private static func wait(_ seconds: Double = 20, until done: () -> Bool) async -> Bool {
        let end = Date.now.addingTimeInterval(seconds)
        while !done() { if Date.now > end { return false }; try? await Task.sleep(for: .milliseconds(50)) }
        return true
    }

    private static func outlines(in view: NSView) -> [NSOutlineView] {
        ((view as? NSOutlineView).map { [$0] } ?? []) + view.subviews.flatMap { outlines(in: $0) }
    }

    // MARK: Self-test

    private static func selfTest(_ app: AppModel) async {
        let folder = Launch.testProject!
        func disk(_ name: String) -> String { (try? String(contentsOf: folder.appending(path: name), encoding: .utf8)) ?? "" }

        check("start questions and plan are there", app.overview?.etappen.count == 5)
        await app.change("gestartet")
        check("progress is on disk", disk(".fisi-verlauf/fortschritt.json").contains("\"gestartet\": true") || disk(".fisi-verlauf/fortschritt.json").contains("\"gestartet\":true"))

        let facts = app.overview?.fakten ?? [:]
        do { try await app.saveFacts(facts.merging(["betrieb": "Selbsttest GmbH", "kammerprofil": "leipzig"]) { _, new in new }, shown: facts); check("the start questions are saved", disk("projektakte.md").contains("Selbsttest GmbH")) }
        catch { check("the start questions are saved", false, error.localizedDescription) }
        await app.change("abgleich-neu", wert: "Selbsttest-Anforderung")
        check("a requirement can be added", app.overview?.abgleich.contains { $0.text == "Selbsttest-Anforderung" } == true)

        // Check, tasks in the plan, second check with comparison
        let file = "selbsttest.md"
        _ = try? await app.api.create(file, "# Projektantrag\n\n## Thema\n\n[[OFFEN: Thema]]\n")
        await app.reloadFilesOrSay()
        app.pick(file)
        let form = CheckForm("check_doc", app: app)
        await form.run()
        check("a check gives a result", form.result != nil, form.error ?? "")
        check("its findings become tasks", app.overview?.lauf("doku")?.aufgaben.isEmpty == false)
        check("the preview gets marks or none, without a crash", app.markers[file] != nil)

        // The PDF comes from tools/selftest.sh. Without Poppler the learner must read what is missing.
        let pdf = "selbsttest.pdf"
        if app.files.contains(pdf) {
            app.pick(pdf)
            let measure = CheckForm("check_pdf", app: app)
            await measure.run()
            let said = measure.result.map { "\($0.titel) \($0.sub) \($0.text)" } ?? measure.error ?? ""
            let poppler = app.info.tools["pdfinfo"] == true && app.info.tools["pdftotext"] == true
            check("the PDF check \(poppler ? "measures the pages" : "names the missing program")",
                  poppler ? measure.result?.kennzahlen.isEmpty == false : said.contains("poppler"), said)
            app.pick(file)
        } else { check("the PDF of the self-test is there", false) }

        // Editor: saved after a pause, conflict is noticed, nothing overwritten
        await app.go(.write)
        await app.editor.open(file)
        app.editor.text += "\nNeue Zeile.\n"
        check("the editor saves", await wait { app.editor.saver?.state == .saved && disk(file).contains("Neue Zeile.") })
        check("the editor marks findings", await wait { !(app.editor.draft?.marken.isEmpty ?? true) })
        try? Data("fremd\n".utf8).write(to: folder.appending(path: file))
        app.editor.text += "Meins.\n"
        check("a foreign change stops the save", await !app.editor.flush() && app.editor.saver?.conflict != nil && disk(file) == "fremd\n")
        await app.go(.plan)
        check("the view with the conflict stays open", app.page == .write)
        await app.editor.saver?.keepMine()
        check("the learner's text wins on request", disk(file).contains("Meins."))
        await app.go(.plan)

        // The same file changed elsewhere while it was open here
        let note = "notiz.md"
        _ = try? await app.api.create(note, "Alt.\n")
        await app.reloadFilesOrSay()
        await app.go(.write)
        await app.editor.open(note)
        await app.go(.plan)
        try? Data("Neu von außen.\n".utf8).write(to: folder.appending(path: note))
        await app.go(.write)
        check("the editor shows a change made elsewhere", app.editor.text == "Neu von außen.\n", app.editor.text)

        // Typed while another file is being opened
        async let opened: Void = app.editor.open(file)
        for _ in 0..<200 { if app.editor.path != note { break }; app.editor.text += "x"; try? await Task.sleep(for: .microseconds(300)) }
        await opened
        try? await Task.sleep(for: .seconds(1))
        check("late typing never puts one file into another", disk(note).hasPrefix("Neu von außen.") && !disk(note).contains("Meins."), disk(note))

        // A file that cannot be read leaves the open one in reach
        try? Data([0xFF, 0xFE, 0xE4]).write(to: folder.appending(path: "kaputt.txt"))
        await app.reloadFilesOrSay()
        let writing = app.editor.path
        await app.editor.open("kaputt.txt")
        check("an unreadable file is reported and the open one stays", app.editor.error != nil && app.editor.path == writing)
        await app.editor.open(writing)
        check("the message goes away", app.editor.error == nil)

        // The check follows the project file
        let check1 = CheckForm("check_antrag", app: app)
        check1.readProfile()
        let berufe = app.info.profiles.berufe
        for beruf in berufe.prefix(2) {
            let shown = app.overview?.fakten ?? [:]
            try? await app.saveFacts(shown.merging(["beruf": beruf.name]) { _, new in new }, shown: shown)
            app.pick(file)
            await check1.run()
            check("the check uses \(beruf.kurz)", check1.values["beruf"] == beruf.key, check1.values["beruf"] ?? "")
        }
        await app.go(.plan)

        // Export asks first
        app.pick(file)
        let export = CheckForm("export", app: app)
        await export.run()
        check("export asks before it runs", export.question != nil && export.result == nil)

        // Guided form
        let before = disk("projektantrag.md")
        await app.go(.antrag)
        await app.antrag.load()
        if app.antrag.blocked != nil { await app.antrag.continueInNewFile() }
        check("the guided form opens", app.antrag.form != nil && app.antrag.blocked == nil, app.antrag.error ?? "")
        if let field = app.antrag.form?.felder.first(where: { !$0.gruppe && !$0.zeitplan }) {
            app.antrag.set(field.nr, .text("Selbsttest im Formular."))
            check("the guided form saves", await app.antrag.flush() && disk(app.antrag.path).contains("Selbsttest im Formular."))
        }
        check("an application of another structure is untouched", app.antrag.path == "projektantrag.md" || disk("projektantrag.md") == before)

        // Calculators
        for kind in CalcModel.Kind.allCases {
            app.calc.kind = kind
            await app.calc.run(app)
            check("calculator \(kind.rawValue)", app.calc.result != nil, app.calc.problem ?? "")
        }
        await app.calc.save(app, as: app.calc.kind.file)
        await app.calc.save(app, as: app.calc.kind.file)
        check("a taken name is asked about", app.calc.taken != nil)
        app.calc.taken = nil
        app.calc.kind = .kosten
        check("a new calculator starts without the old result", app.calc.result == nil)

        // Claude: only the fake of the test script, never a real run
        if Launch.env["FISI_CLAUDE_BIN"] != nil {
            app.pick(file)
            let talk = Conversation("review", app: app)
            talk.request = "Bitte prüfen"
            await talk.start()
            check("a run starts", talk.running, talk.turns.map { "\($0.kind)" }.joined())
            check("a run ends", await wait { !talk.running })
            check("its answer is shown", talk.turns.contains { if case .answer = $0.kind { true } else { false } }, talk.turns.map { "\($0.kind)" }.joined())
            check("its findings are in the plan", app.overview?.ki.isEmpty == false, talk.turns.map { "\($0.kind)" }.joined())
            talk.reply = "Und weiter?"
            await talk.answer()
            check("a follow-up runs", await wait { !talk.running } && talk.turns.filter { if case .user = $0.kind { true } else { false } }.count == 2)
            if let b = app.overview?.ki.first {
                await app.change("ki", id: String(b.index), wert: "erledigt")
                check("a finding of the AI can be closed", app.overview?.ki.first { $0.index == b.index }?.status == "erledigt")
            }
            check("the prompt can be copied", await talk.prompt()?.contains(file) == true)
            await app.reloadHistoryCount()
            struct List: Decodable { let entries: [HistorySummary] }
            if let id = (try? await app.api.get("/api/history") as List)?.entries.first(where: { $0.art == "claude" })?.id, let entry = try? await app.api.get("/api/history/\(id)") as HistoryEntry {
                let old = Conversation(entry: entry, canResume: true, app: app)
                let shown = old.turns.count
                old.reply = "Noch etwas"
                await old.answer()
                check("a talk of the history goes on", await wait { !old.running } && old.turns.count > shown + 1, old.turns.map { "\($0.kind)" }.joined())
            } else { check("a talk is in the history", false) }
            let slow = Conversation("review", app: app)
            slow.request = "LANGSAM"
            await slow.start()
            await slow.cancel()
            check("a run can be stopped", await wait(8) { !slow.running })
            slow.toggleClock()
            check("the clock of the oral exam runs", slow.clock?.isEmpty == false)
            slow.toggleClock()
        }

        // Sidebar: every row that is not a heading can be selected, asked the way a click asks
        let entries = 1 + app.info.phases.count + Page.material.count
        let selectable = NSApp.windows.compactMap(\.contentView).flatMap(outlines).map { list in
            (0..<list.numberOfRows).map { list.item(atRow: $0) as Any }.filter {
                list.delegate?.outlineView?(list, isGroupItem: $0) != true && list.delegate?.outlineView?(list, shouldSelectItem: $0) == true
            }.count
        }
        check("every entry of the sidebar can be clicked", selectable.contains(entries), "\(selectable), expected \(entries)")

        // Other project and back
        let other = folder.deletingLastPathComponent().appending(path: "\(folder.lastPathComponent)-2")
        try? FileManager.default.createDirectory(at: other, withIntermediateDirectories: true)
        check("the project changes", await app.switchProject(to: other) && !app.files.contains(file))
        check("and back", await app.switchProject(to: folder) && app.files.contains(file))

        // The server dies with unsaved text in the editor and in the form
        await app.go(.antrag)
        await app.antrag.load()
        if app.antrag.blocked != nil { await app.antrag.continueInNewFile() }
        await app.editor.open(file)
        let killer = Process()
        killer.executableURL = URL(fileURLWithPath: "/usr/bin/pkill")
        killer.arguments = ["-P", String(ProcessInfo.processInfo.processIdentifier), "-f", "fisi-gui.py"]
        try? killer.run()
        app.editor.text += "Vor dem Neustart.\n"
        if let field = app.antrag.form?.felder.first(where: { !$0.gruppe && !$0.zeitplan }) { app.antrag.set(field.nr, .text("Formular vor dem Neustart.")) }
        check("the end of the server is noticed", await wait { app.boot != .ready && app.boot != .starting })
        check("unsaved text is not reported as saved", await !app.flush())
        await app.start()
        check("the server starts again", app.boot == .ready, "\(app.boot)")
        check("both texts are saved after the restart", await app.flush() && disk(file).contains("Vor dem Neustart.") && disk(app.antrag.path).contains("Formular vor dem Neustart."))

        // The red button with a text that cannot be saved: "Zurück zum Text" brings the window back
        await app.go(.write)
        await app.editor.open(file)
        try? Data("fremd\n".utf8).write(to: folder.appending(path: file))
        app.editor.text += "Behalten.\n"
        let api = app.api
        asked = false
        let answer = Timer(timeInterval: 0.2, repeats: true) { _ in MainActor.assumeIsolated { if NSApp.modalWindow != nil { asked = true; NSApp.stopModal(withCode: .alertFirstButtonReturn) } } }
        RunLoop.main.add(answer, forMode: .common)
        RunLoop.main.perform { MainActor.assumeIsolated { window?.performClose(nil) } }
        check("closing the window asks about unsaved text", await wait(10) { asked })
        answer.invalidate()
        check("the window comes back with the text", await wait(5) { window?.isVisible == true } && app.page == .write && app.editor.text.contains("Behalten.") && app.api === api)
        await app.editor.saver?.keepMine()

        // Quitting right after typing: tools/selftest.sh looks at the file and for a server left behind.
        await app.editor.open(file)
        app.editor.text += "Letzte Zeile.\n"
    }

    // MARK: Snapshots

    private static func snapshots(_ app: AppModel, to dir: String) async {
        try? FileManager.default.createDirectory(atPath: dir, withIntermediateDirectories: true)
        let only = Launch.env["APP_SNAPSHOT_PAGES"].map { Set($0.split(separator: ",").map(String.init)) }
        if let size = Launch.env["APP_SNAPSHOT_SIZE"]?.split(separator: "x").compactMap({ Double($0) }), size.count == 2 {
            window?.setContentSize(NSSize(width: size[0], height: size[1]))
        }
        func shot(_ name: String, wait seconds: Double = 0.7, _ prepare: () async -> Void) async {
            guard only?.contains(name) ?? true else { return }
            await prepare()
            try? await Task.sleep(for: .seconds(seconds))
            capture("\(dir)/\(name).png")
        }
        await shot("intake") { app.intake = "" }
        app.intake = nil
        await app.change("gestartet")
        let antrag = app.files.first { $0 == "projektantrag.md" } ?? app.files.first { $0.hasSuffix(".md") } ?? ""
        await shot("check", wait: 1) { app.pick(antrag); await app.open(.action("check_antrag")); await Task.yield(); try? await Task.sleep(for: .seconds(0.3)); await app.forms["check_antrag"]?.run() }
        await shot("plan") { await app.go(.plan) }
        for phase in app.info.phases { await shot("phase-\(phase.key)") { await app.go(.phase(phase.key), tool: .steps) } }
        await shot("export") { await app.open(.action("export")) }
        await shot("economics") { await app.open(.action("wirtschaftlichkeit")) }
        await shot("mode") { await app.open(.mode("review")) }
        await shot("exam") { await app.open(.mode("fachgespraech")) }
        await shot("antrag", wait: 1.5) { await app.go(.antrag) }
        await shot("write", wait: 2) { await app.go(.write); await app.editor.open(antrag) }
        for kind in CalcModel.Kind.allCases { await shot("calc-\(kind.rawValue)", wait: 1.2) { app.calc.kind = kind; await app.go(.calc) } }
        await shot("templates") { await app.go(.templates) }
        await shot("library") { await app.go(.library) }
        await shot("history", wait: 1.5) { if app.historyCount == 0 { app.pick(antrag); await CheckForm("check_antrag", app: app).run() }; await app.go(.history) }
        await shot("setup") { await app.go(.setup) }
        // States that need some work first; on the copy of the project only.
        await shot("antrag-form", wait: 1.5) { await app.go(.antrag); await app.antrag.load(); if app.antrag.blocked != nil { await app.antrag.continueInNewFile() } }
        await shot("check-findings", wait: 1) { await findings(app); app.pick("befunde.md"); await app.open(.action("check_antrag")); try? await Task.sleep(for: .seconds(0.3)); await app.forms["check_antrag"]?.run() }
        await shot("plan-findings") { await app.go(.plan) }
        await shot("write-findings", wait: 2.5) { await findings(app); await app.go(.write); await app.editor.open("befunde.md"); app.editor.action = "check_antrag" }
        if Launch.env["FISI_CLAUDE_BIN"] != nil {
            await shot("talk", wait: 2) { await app.open(.mode("review")); try? await Task.sleep(for: .seconds(0.3)); app.talks["review"]?.request = "Bitte prüfen"; await app.talks["review"]?.start() }
        }
        await shot("preview", wait: 1) { await app.go(.plan); app.show(antrag, line: 12) }
        print("SNAPSHOT done \(dir)")
    }

    private static func findings(_ app: AppModel) async {
        guard !app.files.contains("befunde.md") else { return }
        _ = try? await app.api.create("befunde.md", "# Projektantrag\n\n## 1. Thema\n\n[[OFFEN: Thema]]\n\n## 2. Zeitplanung\n\n| Phase | Stunden |\n|---|---|\n| Analyse | 10 |\n| Umsetzung | 20 |\n| **Summe** | **40** |\n")
        await app.reloadFilesOrSay()
    }

    private static var window: NSWindow? { NSApp.windows.first { $0.canBecomeMain && !$0.isSheet } }

    /// The real window. Needs Screen Recording for the program that started this one; otherwise the view tree is drawn.
    private static func capture(_ path: String) {
        guard let window else { print("SNAPSHOT no window"); return }
        window.makeKeyAndOrderFront(nil)
        try? FileManager.default.removeItem(atPath: path)
        let shot = Process()
        shot.executableURL = URL(fileURLWithPath: "/usr/sbin/screencapture")
        shot.arguments = ["-x", "-o", "-l", String(window.windowNumber), path]
        try? shot.run()
        shot.waitUntilExit()
        if FileManager.default.fileExists(atPath: path) { print("SNAPSHOT \(path)"); return }
        guard let view = window.contentView?.superview, let rep = view.bitmapImageRepForCachingDisplay(in: view.bounds) else { return }
        view.cacheDisplay(in: view.bounds, to: rep)
        try? rep.representation(using: .png, properties: [:])?.write(to: URL(fileURLWithPath: path))
        print("SNAPSHOT \(path) (fallback without Screen Recording)")
    }
}
