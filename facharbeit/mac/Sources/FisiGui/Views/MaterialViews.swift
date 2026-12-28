import FisiGuiKit
import SwiftUI

private struct Doc: Decodable { let text: String }

struct TemplatesView: View {
    @Environment(AppModel.self) private var app
    @State private var items: [Library.Item] = []
    @State private var text = ""
    @State private var target = ""
    @State private var made: String?
    @State private var error: String?

    var body: some View {
        ListDetail(selection: Binding<String?>(get: { app.template }, set: { if let t = $0 { app.template = t } })) {
            ForEach(items) { ListRow(title: $0.title, sub: $0.name, symbol: "doc.on.doc").tag($0.name) }
        } content: {
            let title = items.first { $0.name == app.template }?.title ?? app.template
            Detail {
                PageHead(title: title, lede: "Du arbeitest immer in einer Kopie in Deinem Projektordner. Das Original bleibt unverändert.")
                Field(label: "Dateiname der Kopie", hint: "Unterordner sind möglich, wenn es sie schon gibt: anlagen/testprotokoll.md") { InputBox(text: $target).frame(maxWidth: 400) }
                Button("In den Projektordner kopieren") { Task { await copy() } }.buttonStyle(.primary).disabled(target.trimmingCharacters(in: .whitespaces).isEmpty)
                if let made {
                    Notice(text: "Kopie angelegt: \(made)", sub: "Sie ist oben als Datei gewählt. Die Platzhalter füllst Du unter „Schreiben“ oder mit „Abschnitt schreiben“.")
                    Button("Unter „Schreiben“ öffnen") { Task { await app.editor.open(made); await app.go(.write) } }.buttonStyle(.secondary)
                }
                if let error { Notice(text: error, isError: true) }
                if !text.isEmpty { MarkdownText(text, skipTitle: title).framed(Space.xxl) }
            }
            .id(app.template)
        }
        .task(id: app.template) {
            (target, made, error, text) = (app.template, nil, nil, "")
            do {
                if items.isEmpty { items = (try await app.api.get("/api/library") as Library).templates }
                text = (try await app.api.get("/api/library/doc", ["kind": "templates", "name": app.template]) as Doc).text
            } catch { if !Task.isCancelled { self.error = error.localizedDescription } }
        }
    }

    private func copy() async {
        do {
            let r: JSON = try await app.api.post("/api/template/copy", ["name": app.template, "target": target])
            let file = r["file"].string ?? target
            try await app.reloadFiles()
            app.pick(file)
            (made, error) = (file, nil)
        } catch { (made, self.error) = (nil, error.localizedDescription) }
    }
}

struct LibraryView: View {
    @Environment(AppModel.self) private var app
    @State private var library: Library?
    @State private var text = ""
    @State private var error: String?

    var body: some View {
        let parts = app.reading.split(separator: ":", maxSplits: 1).map(String.init)
        let example = parts[0] == "examples"
        let item = (example ? library?.examples : library?.references)?.first { $0.name == parts[1] }
        ListDetail(selection: Binding<String?>(get: { app.reading }, set: { if let r = $0 { app.reading = r } })) {
            if let library {
                Section("Referenzen") { ForEach(library.references) { ListRow(title: $0.title, sub: $0.name, symbol: "book").tag("references:\($0.name)") } }
                Section("Lernbeispiele (fiktiv)") { ForEach(library.examples) { ListRow(title: $0.title, sub: $0.name, symbol: "doc.text").tag("examples:\($0.name)") } }
            }
        } content: {
            Detail(width: 880) {
                PageHead(title: item?.title ?? "", lede: "\(example ? "Beispiel" : "Referenz") aus dem Skill · \(parts[1])")
                if example { Notice(text: "Lernbeispiel, frei erfunden.", sub: "Betrieb, Zahlen und Messwerte gibt es nicht. Übernimm nichts davon in Deine Arbeit.") }
                if let error { Notice(text: error, isError: true) }
                if parts[1].hasSuffix(".csv") { CodeBlock(text: text) } else if !text.isEmpty { MarkdownText(text, skipTitle: item?.title ?? "") }
            }
            .id(app.reading)
        }
        .task(id: app.reading) {
            (text, error) = ("", nil)
            do {
                if library == nil { library = try await app.api.get("/api/library") }
                text = (try await app.api.get("/api/library/doc", ["kind": parts[0], "name": parts[1]]) as Doc).text
            } catch { if !Task.isCancelled { self.error = error.localizedDescription } }
        }
    }
}

struct HistoryView: View {
    @Environment(AppModel.self) private var app
    @State private var entries: [HistorySummary]?
    @State private var selection: String?
    @State private var entry: HistoryEntry?
    @State private var talk: Conversation?
    @State private var shown: CheckResult?
    @State private var error: String?
    @State private var clearing = false

    var body: some View {
        Group {
            if let entries, entries.isEmpty {
                Detail {
                    PageHead(title: "Verlauf", lede: "Jede Prüfung und jedes Gespräch mit Claude wird im Projektordner abgelegt (Ordner .fisi-verlauf) und steht nach einem Neustart wieder hier.")
                    Button("Zur ersten Prüfung") { Task { await app.open(.action("check_antrag")) } }.buttonStyle(.primary)
                }
            } else if let entries {
                ListDetail(selection: $selection) {
                    ForEach(entries) { e in
                        ListRow(title: e.label ?? e.key, sub: [time(e.zeit), e.datei ?? "", e.kurz ?? ""].filter { !$0.isEmpty }.joined(separator: " · "),
                                symbol: e.art == "claude" ? "bubble.left" : PhaseView.symbol(e.key)).tag(e.id)
                    }
                    Button("Verlauf leeren …") { clearing = true }.buttonStyle(.textLink).padding(.vertical, Space.sm)
                } content: { detail }
            } else { Detail { if let error { Notice(text: error, isError: true) } } }
        }
        .task(id: "\(app.epoch)|\(app.historyCount)") { await load() }
        .task(id: selection) { await open() }
        .confirmationDialog("Alle \(entries?.count ?? 0) Einträge löschen?", isPresented: $clearing) {
            Button("Löschen", role: .destructive) { Task { await clear() } }
            Button("Abbrechen", role: .cancel) {}
        } message: { Text("Gelöschte Prüfungen und Gespräche lassen sich nicht wiederherstellen. Deine Dokumente bleiben.") }
    }

    private var detail: some View {
        Detail {
            if let error { Notice(text: error, isError: true) }
            if let entry {
                PageHead(title: entry.label ?? entry.key, lede: [entry.datei ?? "", time(entry.zeit), entry.kammer.map(app.chamberName) ?? ""].filter { !$0.isEmpty }.joined(separator: " · "))
                if entry.reportOmitted == true { Notice(text: "Der Prüfbericht war zu groß für den Verlauf.", sub: "Für die vollständigen Befunde starte die Prüfung erneut.") }
                else if let shown { ResultView(result: shown, file: entry.datei ?? "") }
                if entry.truncated == true { Notice(text: "Gespräch gekürzt.", sub: "Teile des Gesprächs waren zu groß für den Verlauf und fehlen hier.") }
                if let document = entry.dokument { documentLine(document, entry) }
                if let talk { TalkView(talk: talk) }
            }
        }
        .safeAreaInset(edge: .bottom, spacing: 0) { if let talk { ReplyBar(talk: talk, canRestart: false) } }
        .id(entry?.id)
    }

    @ViewBuilder private func documentLine(_ document: DocumentState, _ entry: HistoryEntry) -> some View {
        if document.stand == "aktuell" { Text(document.sub).hint() }
        else { Notice(text: document.titel, sub: document.sub) }
        if document.neu, let file = entry.datei {
            Button("Neues Gespräch mit der aktuellen Fassung") { app.pick(file); Task { await app.open(.mode(entry.key)) } }.buttonStyle(.secondary)
        }
    }

    private func time(_ iso: String) -> String { (try? app.core.run("fmtTime", JSON.string(iso))) ?? iso }

    private func load() async {
        struct List: Decodable { let entries: [HistorySummary] }
        do {
            let list = (try await app.api.get("/api/history") as List).entries
            entries = list
            if !list.contains(where: { $0.id == selection }) { selection = list.first?.id }
        } catch { if !Task.isCancelled { self.error = error.localizedDescription } }
    }

    private func open() async {
        guard let selection else { (entry, talk, shown) = (nil, nil, nil); return }
        do {
            let new: HistoryEntry = try await app.api.get("/api/history/\(selection)")
            guard !Task.isCancelled else { return }
            if let result = new.result, new.reportOmitted != true {
                shown = try app.core.run("result", ["ergebnis": result, "datei": .string(new.datei ?? ""), "zeit": .string(new.zeit), "stand": .string(app.info.skill_version ?? "")] as JSON)
            } else { shown = nil }
            // A run started from here goes on when the person looks elsewhere: show it again, not a copy without it.
            if let active = app.activeTalk, active.historyId == new.id { talk = active }
            else { talk = new.art == "claude" ? Conversation(entry: new, canResume: true, app: app) : nil }
            (entry, error) = (new, nil)
        } catch { if !Task.isCancelled { (entry, talk, shown, self.error) = (nil, nil, nil, error.localizedDescription) } }
    }

    private func clear() async {
        do { let _: JSON = try await app.api.post("/api/history/clear", [:] as JSON); selection = nil; entry = nil; await app.reloadHistoryCount(); await load() }
        catch { app.say(error.localizedDescription) }
    }
}

struct SetupView: View {
    @Environment(AppModel.self) private var app
    @State private var probe: (ok: Bool?, reason: String)?
    private static let tools = [
        ("claude", "Claude Code", "Alle Aufgaben „Mit Claude“. Ohne Claude Code kannst Du den Prompt kopieren."),
        ("pandoc", "pandoc", "DOCX, ODT, RTF und HTML lesen; jeder Export."), ("typst", "typst", "Export als PDF."),
        ("pdftotext", "pdftotext", "PDF-Dateien mit Textebene prüfen."), ("pdfinfo", "pdfinfo", "Antrag und Nachweisblatt in die Abgabe-PDF einbinden."),
        ("mmdc", "mermaid-cli", "Mermaid-Diagramme beim Export zeichnen."),
    ]

    var body: some View {
        let info = app.info!
        Detail {
            PageHead(title: "Einrichtung", lede: "Wo Deine Unterlagen liegen und welche Programme auf diesem Rechner gefunden wurden.")
            SectionTitle("Projektordner")
            VStack(alignment: .leading, spacing: Space.md) {
                Text(info.project_dir).font(Fonts.mono).textSelection(.enabled)
                Text("Der Ordner mit Deinem Antrag und Deiner Dokumentation. \(app.files.count) Dokumente gefunden.").hint()
                HStack(spacing: Space.sm) {
                    Button("Anderen Ordner wählen …") { app.pickProject() }.buttonStyle(.primary)
                    Button("Im Finder zeigen") { NSWorkspace.shared.open(URL(fileURLWithPath: info.project_dir)) }.buttonStyle(.secondary)
                }
            }
            .frame(maxWidth: .infinity, alignment: .leading).framed(Space.lg)
            SectionTitle("Programme")
            Rows(data: Self.tools, id: \.0) { key, name, what in
                let state = status(key, info)
                HStack(alignment: .firstTextBaseline, spacing: Space.md) {
                    Image(systemName: state.symbol).foregroundStyle(state.color).frame(width: 16).accessibilityHidden(true)
                    Text(name).font(Fonts.strong).frame(width: 104, alignment: .leading)
                    Text("\(state.text) \(what)").foregroundStyle(Ink.muted).fixedSize(horizontal: false, vertical: true)
                }
            }
            ClaudeLine()
            Text("Markdown-Dateien lassen sich ohne jedes dieser Programme prüfen.").hint()
            SectionTitle("Berufsprofile")
            TableBlock(rows: [["Beruf", "Fachrichtung", "Projektrahmen", "Fundstelle"]] + info.profiles.berufe.map { b in
                [AttributedString(b.kurz), AttributedString(b.fachrichtung), AttributedString(b.max_stunden.map { "höchstens \($0.formatted(.number.locale(Locale(identifier: "de_DE")))) h" } ?? ""), AttributedString(b.fundstelle)]
            })
            ForEach(info.profiles.kammern) { k in VStack(alignment: .leading, spacing: 2) { Text(k.name).font(Fonts.strong); Text(k.hinweis).hint().fixedSize(horizontal: false, vertical: true) } }
            SectionTitle("Skill")
            Text("abschlussarbeit \(info.skill_version ?? "") · \(info.skill_dir)").hint().textSelection(.enabled)
        }
        .task {
            guard info.tools["mmdc"] == true else { return }
            // Installed is not enough: mermaid-cli needs a browser of its own.
            struct Probe: Decodable { let ok: Bool?; let reason: String? }
            do { let p: Probe = try await app.api.get("/api/tools/mmdc"); probe = (p.ok, p.reason ?? "") }
            catch { if !Task.isCancelled { probe = (nil, "Probe nicht möglich: \(error.localizedDescription)") } }
        }
    }

    private func status(_ key: String, _ info: Info) -> (symbol: String, color: Color, text: String) {
        let found = key == "claude" ? info.claude != nil : info.tools[key] == true
        guard found else { return ("minus", Ink.muted, "Nicht gefunden.") }
        guard key == "mmdc" else { return ("checkmark", Ink.ok, "Gefunden.") }
        guard let probe else { return ("minus", Ink.muted, "Gefunden, Probe-Diagramm läuft …") }
        if probe.ok == true { return ("checkmark", Ink.ok, "Gefunden und funktioniert.") }
        return probe.ok == nil ? ("minus", Ink.muted, "Gefunden. \(probe.reason)") : ("exclamationmark.triangle", Ink.strict, "Gefunden, funktioniert aber nicht. \(probe.reason)")
    }
}
