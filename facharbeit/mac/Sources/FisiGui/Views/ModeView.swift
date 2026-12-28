import FisiGuiKit
import SwiftUI

/// One task with Claude: request, options, conversation.
struct ModeView: View {
    @Environment(AppModel.self) private var app
    let mode: Info.Mode
    @Bindable var talk: Conversation
    @State private var prompt: String?

    var body: some View {
        let hasClaude = app.info.claude != nil
        Detail {
            PageHead(title: mode.label, lede: mode.purpose.isEmpty ? "" : "\(mode.purpose).")
            if !mode.not_for.isEmpty { notFor }
            if hasClaude { ClaudeLine() }
            else { Notice(text: "Claude Code wurde auf diesem Rechner nicht gefunden.", sub: "Du kannst den Prompt kopieren und in Claude einfügen. Die Aufgaben „Ohne KI“ funktionieren ohne Claude Code.") }
            Field(label: "Dein Anliegen", hint: mode.input.isEmpty ? "" : "Der Modus erwartet: \(mode.input.replacing(/[<>\[\]]/, with: "")). Die Datei wählst Du oben in der Leiste.") {
                TextBox(text: $talk.request, placeholder: mode.without_input.isEmpty ? "" : "Leer lassen: Claude wird \(mode.without_input.prefix(1).lowercased() + mode.without_input.dropFirst())")
            }
            options
            HStack(spacing: Space.sm) {
                Button(mode.chat ? "Gespräch starten" : "Starten") { Task { await talk.start() } }.buttonStyle(.primary).disabled(!hasClaude || app.activeTalk != nil)
                Button(prompt == nil ? "Prompt anzeigen" : "Prompt ausblenden") {
                    if prompt == nil { Task { prompt = await talk.prompt() } } else { prompt = nil }
                }
                .buttonStyle(.secondary)
                Button("Prompt kopieren") { Task { if let text = await talk.prompt() { app.copy(text, "Prompt kopiert") } } }.buttonStyle(.secondary)
            }
            Text(app.file.isEmpty ? "Ohne Datei: Claude fragt nach, was fehlt." : "Datei: \(app.file)").hint()
            Text("Kammer: \(app.overview.flatMap { $0.kammer.name.isEmpty ? nil : $0.kammer.name } ?? "noch nicht festgelegt")").hint()
            if let prompt { CodeBlock(text: prompt) }
            TalkView(talk: talk)
        }
        .safeAreaInset(edge: .bottom, spacing: 0) { ReplyBar(talk: talk) }
    }

    private var notFor: some View {
        // "`/fisi-ihk`" becomes the name of that task, with a button that opens it.
        let others = mode.not_for.matches(of: /`\/fisi-([a-z]+)`/).compactMap { app.info.mode(String($0.1)) }
        let text = mode.not_for.replacing(/`\/fisi-([a-z]+)`/) { m in "„\(app.info.mode(String(m.1))?.label ?? String(m.1))“" }.replacingOccurrences(of: "`", with: "")
        return VStack(alignment: .leading, spacing: Space.xs) {
            Text("Nicht dafür: \(text)").hint()
            if !others.isEmpty { Flow(spacing: Space.md) { ForEach(others) { m in Button(m.label) { Task { await app.open(.mode(m.key)) } }.buttonStyle(.textLink).font(Fonts.small) } } }
        }
    }

    private func pick(_ label: String, _ value: Binding<String>, _ options: [(String, String)]) -> some View {
        Field(label: label) {
            Picker(label, selection: value) { ForEach(options, id: \.0) { Text($0.1).tag($0.0) } }.pickerStyle(.segmented).labelsHidden().fixedSize()
        }
    }

    @ViewBuilder private var options: some View {
        let reviews = (try? app.core.run("isReview", JSON.string(mode.key), as: Bool.self)) ?? false
        if app.info.claude_unsafe {
            Notice(text: "Ohne Rechteprüfung gestartet: Claude darf in diesem Lauf alle Befehle ausführen und überall schreiben, auch außerhalb des Projektordners.")
        } else {
            pick("Was Claude darf", $talk.permission, [("read", "Nur lesen"), ("edit", "Dateien ändern")])
            Text("„Dateien ändern“ erlaubt Claude, Dateien in Deinem Projektordner zu schreiben. Andere Ordner bleiben gesperrt." + (reviews ? " Mit „Nur lesen“ und einer gewählten Datei kommen die Ergebnisse auch als KI-Befunde in den Fahrplan." : "")).hint()
        }
        if mode.key == "praesentation" {
            Field(label: "Folien", hint: "Oben in der Leiste wählst Du die Dokumentation, hier die Folien. PowerPoint vorher als PDF speichern.") {
                FileChoice(label: "Folien", value: $talk.folien, files: app.files(".pdf", ".md", ".txt"), empty: "Noch keine Folien")
            }
        }
        if mode.key == "fachgespraech" {
            FieldGrid {
                Field(label: "Rolle des Ausschusses in Deiner Präsentation") {
                    Choice(label: "Rolle des Ausschusses", value: $talk.ausschuss, options: [("keine", "Keine besondere Rolle"), ("kunde", "Kunde"), ("geschaeftsleitung", "Geschäftsleitung"), ("projektteam", "Projektteam / IT-Betrieb")])
                }
                Field(label: "Prüferrolle") {
                    Choice(label: "Prüferrolle", value: $talk.rolle, options: [("gemischt", "Gemischt"), ("fachlich", "Fachlich-technisch"), ("wirtschaftlich", "Wirtschaftlich"), ("grundlagen", "Grundlagen"), ("kritisch", "Kritisch nachhakend"), ("vorschlagen", "Vorschlagen lassen"), ("kurz_wirtschaft", "Kurzrunde Wirtschaftlichkeit")])
                }
            }
            Text("Kurzrunde: Du hakst ab, was auf Deine Rechnung zutrifft, und übst höchstens fünf Fragen dazu, ohne Punkte.").hint()
            Text("Nur Texteingabe. Am Ende gibt es Punkte und eine Note als unverbindliche Übungseinschätzung: keine Prognose, kein Bestehen.").hint()
        }
        DisclosureGroup("Weitere Einstellungen") {
            Field(label: "Modell", hint: "Leer lassen, wenn Du nichts Bestimmtes brauchst.") { InputBox(text: $talk.model, placeholder: "Standard von Claude Code") }.padding(.top, Space.md)
        }
    }
}

struct TalkView: View {
    @Environment(AppModel.self) private var app
    @Bindable var talk: Conversation

    var body: some View {
        VStack(alignment: .leading, spacing: Space.lg) {
            ForEach(talk.turns) { turn in view(turn).id("turn-\(turn.id)") }
        }
        .id("gespraech")
    }

    @ViewBuilder private func view(_ turn: Conversation.Turn) -> some View {
        switch turn.kind {
        case .user(let text):
            VStack(alignment: .leading, spacing: Space.xs) { Text("Du").font(Fonts.smallStrong); Text(text).textSelection(.enabled) }
                .frame(maxWidth: .infinity, alignment: .leading).framed(Space.md)
        case .answer(let speaker, let text):
            VStack(alignment: .leading, spacing: Space.sm) { Text(speaker).font(Fonts.smallStrong); MarkdownText(text) }
        case .steps(let list):
            DisclosureGroup("\(list.count) \(list.count == 1 ? "Arbeitsschritt" : "Arbeitsschritte")") {
                VStack(alignment: .leading, spacing: Space.xs) { ForEach(Array(list.enumerated()), id: \.offset) { Text($0.element).font(Fonts.mono) } }
                    .foregroundStyle(Ink.muted).frame(maxWidth: .infinity, alignment: .leading).padding(.top, Space.sm)
            }
            .font(Fonts.small)
        case .error(let text): Notice(text: text, isError: true)
        case .notice(let text): Notice(text: text)
        case .note(let text): Text(text).hint()
        case .deniedExport(let export):
            VStack(alignment: .leading, spacing: Space.md) {
                Notice(text: "Claude durfte einen Aufruf des Export-Skripts nicht ausführen.",
                       sub: "Dieser Aufruf hat nichts geschrieben. Eine vorhandene Ausgabedatei kann also älter sein. Der lokale Export läuft ohne KI.")
                Button("Lokal exportieren") { Task { await app.exportLocally(export) } }.buttonStyle(.secondary)
            }
        }
    }
}

/// Answer field and state of the round. Stays at the lower edge, so a long answer never pushes it out of sight.
struct ReplyBar: View {
    @Environment(AppModel.self) private var app
    @Bindable var talk: Conversation
    /// An entry of the history is only continued, never emptied.
    var canRestart = true

    var body: some View {
        if talk.running || talk.session != nil {
            VStack(alignment: .leading, spacing: Space.sm) {
                HStack(spacing: Space.sm) {
                    if talk.running { ProgressView().controlSize(.small).accessibilityHidden(true) }
                    Text(talk.status).hint()
                    Spacer(minLength: 0)
                    if let clock = talk.clock { Text(clock).hint() }
                }
                if app.info.claude == nil { Text("Zum Fortsetzen fehlt Claude Code.").hint() }
                else {
                    TextBox(text: $talk.draft.text, placeholder: "Antwort oder Rückfrage", height: 56).frame(maxHeight: 96).accessibilityLabel("Deine Antwort")
                    Flow {
                        Button("Senden") { Task { await talk.answer() } }.buttonStyle(.primary).keyboardShortcut(.return)
                            .disabled(talk.session == nil || !talk.draft.canSend || app.activeTalk != nil).help("Senden (⌘↩)")
                        if talk.running { Button("Abbrechen", systemImage: "stop.fill") { Task { await talk.cancel() } }.buttonStyle(.secondary) }
                        else {
                            if talk.mode == "fachgespraech", talk.draft.phase != .closed {
                                Button("Runde auswerten") { Task { await talk.evaluate() } }.buttonStyle(.secondary).disabled(app.activeTalk != nil)
                            }
                            if canRestart { Button("Neue Runde") { talk.restart() }.buttonStyle(.secondary).help("Leert das Gespräch hier. Es bleibt im Verlauf.") }
                        }
                        if talk.mode == "fachgespraech" { Button(talk.clock == nil ? "Uhr einblenden" : "Uhr ausblenden") { talk.toggleClock() }.buttonStyle(.secondary) }
                    }
                }
            }
            .padding(.horizontal, Space.xxl).padding(.vertical, Space.md)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(Ink.panel)
            .overlay(alignment: .top) { Rectangle().fill(Ink.line).frame(height: 1) }
            .accessibilityElement(children: .contain)
            .accessibilityLabel("Antworten")
        }
    }
}
