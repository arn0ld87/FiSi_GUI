import FisiGuiKit
import SwiftUI

/// One phase: its steps, its checks without AI and its tasks with Claude.
struct PhaseView: View {
    @Environment(AppModel.self) private var app
    let key: String

    var body: some View {
        if let phase = app.info.phases.first(where: { $0.key == key }) {
            ListDetail(selection: Binding<Tool?>(get: { app.tools[key] ?? .steps }, set: { if let t = $0 { app.tools[key] = t } })) {
                ListRow(title: "Schritte", sub: "Was in dieser Phase zu tun ist", symbol: "checklist").tag(Tool.steps)
                if !phase.actions.isEmpty {
                    Section("Ohne KI") {
                        ForEach(phase.actions.compactMap(app.info.action)) { a in ListRow(title: a.label, sub: a.purpose, symbol: Self.symbol(a.key)).tag(Tool.action(a.key)) }
                    }
                }
                Section("Mit Claude") {
                    ForEach(phase.modes.compactMap(app.info.mode)) { m in ListRow(title: m.label, sub: m.purpose, symbol: "bubble.left").tag(Tool.mode(m.key)) }
                }
            } content: {
                switch app.tools[key] ?? .steps {
                case .steps: StepsView(key: key)
                case .action(let a): CheckView(form: form(a)).id("a:\(a)|\(app.epoch)")
                case .mode(let m): if let mode = app.info.mode(m) { ModeView(mode: mode, talk: talk(m)).id("m:\(m)|\(app.epoch)") }
                }
            }
        }
    }

    private func form(_ key: String) -> CheckForm {
        if let known = app.forms[key] { return known }
        let new = CheckForm(key, app: app)
        app.forms[key] = new
        return new
    }
    private func talk(_ key: String) -> Conversation {
        if let known = app.talks[key] { return known }
        let new = Conversation(key, app: app)
        app.talks[key] = new
        return new
    }
    static func symbol(_ action: String) -> String {
        ["check_antrag": "sum", "check_doc": "doc.text.magnifyingglass", "check_pdf": "ruler", "wirtschaftlichkeit": "eurosign", "export": "square.and.arrow.up"][action] ?? "doc"
    }
}

private struct StepsView: View {
    @Environment(AppModel.self) private var app
    let key: String
    private static let roles = ["antrag": "antrag", "doku": "doku", "pruefen": "doku", "abgabe": "doku"]

    var body: some View {
        if let view = app.overview, let phase = view.etappen.first(where: { $0.key == key }) {
            Detail {
                if let next = phase.naechster { NextStep(step: next, phase: key) }
                else {
                    PageHead(title: phase.label)
                    Notice(text: phase.uebersprungen ? "Diese Phase hast Du übersprungen." : "In dieser Phase ist nichts mehr offen.")
                }
                if key == "abgabe", view.ki.contains(where: { $0.status == "offen" }) { Notice(text: view.kiTitel) }
                SectionTitle("Schritte")
                Rows(data: phase.schritte, id: \.id) { s in
                    HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
                        Image(systemName: s.fertig ? "checkmark" : "circle").foregroundStyle(s.fertig ? Ink.ok : Ink.muted).frame(width: 16).accessibilityLabel(s.fertig ? "erledigt" : "offen")
                        Text(s.titel).foregroundStyle(s.fertig ? Ink.muted : Ink.text)
                        Spacer()
                        if s.selbst == true, s.fertig { Button("Zurücknehmen") { Task { await app.change("schritt", id: s.ziel.id ?? s.id, an: false) } }.buttonStyle(.textLink) }
                    }
                }
                if let role = phase.schritte.first(where: { $0.ziel.art == "rolle" })?.ziel.rolle { RoleChooser(role: role, view: view) }
                if let role = Self.roles[key] { Tasks(role: role, view: view, onlyGaps: key == "doku") }
                Checklist(phase: key, items: view.checklisten[key] ?? [])
                if key == "pruefen" { Comparison(view: view) }
                ClaudeHelp(phase: key)
                Button(phase.uebersprungen ? "Phase wieder aufnehmen" : "Diese Phase brauche ich nicht") {
                    Task { await app.change("etappe", id: key, an: !phase.uebersprungen) }
                }
                .buttonStyle(.textLink)
            }
        }
    }
}

private struct RoleChooser: View {
    @Environment(AppModel.self) private var app
    let role: String
    let view: Overview
    @State private var choice = ""
    var body: some View {
        let files = app.files(".md", ".txt").filter { $0 != "projektakte.md" }
        VStack(alignment: .leading, spacing: Space.md) {
            SectionTitle(role == "doku" ? "Welche Datei ist Deine Projektdokumentation?" : "Welche Datei ist Dein Projektantrag?")
            Field(label: "Datei", hint: "Noch keine? Leg eine Kopie der Vorlage an oder leg Deine eigene Datei in den Projektordner.") {
                FileChoice(label: "Datei", value: $choice, files: files, empty: files.isEmpty ? "Noch keine Datei" : "Datei wählen …")
            }
            Flow {
                Button("Übernehmen") { app.pick(choice); Task { await app.change("rolle", id: role, wert: choice) } }.disabled(choice.isEmpty || choice == view.rollen[role])
                Button("Vorlage anlegen") {
                    app.template = role == "antrag" ? "ihk-projektantrag.md" : "ihk-projektdokumentation.md"
                    Task { await app.go(.templates) }
                }
                Button("Projektordner öffnen") { NSWorkspace.shared.open(URL(fileURLWithPath: app.info.project_dir)) }
            }
            .buttonStyle(.secondary)
        }
        .id("rolle")
        .onChange(of: view.rollen[role] ?? "", initial: true) { _, new in choice = files.contains(new) ? new : "" }
    }
}

private struct Tasks: View {
    @Environment(AppModel.self) private var app
    let role: String
    let view: Overview
    let onlyGaps: Bool
    @State private var open: Set<String> = []

    var body: some View {
        SectionTitle("Aufgaben aus der letzten Prüfung")
        if let run = view.lauf(role) {
            let tasks = run.aufgaben.filter { !onlyGaps || $0.luecke }
            if run.geaendert { Notice(text: "Datei, Prüfprofil oder Regeln sind nicht mehr auf dem geprüften Stand.", sub: "Prüf sie erneut, dann siehst Du, was behoben ist.") }
            Text("Prüfung vom \(run.zeit), \(run.datei). Eine Aufgabe ist erledigt, wenn die nächste Prüfung sie nicht mehr findet.").hint()
            if tasks.isEmpty { Text("Die letzte Prüfung hat hier nichts mehr gefunden. Das ist kein Urteil über die Abgabe.").hint() }
            else {
                Rows(data: tasks, id: \.id) { t in
                    DisclosureGroup(isExpanded: Binding(get: { open.contains(t.id) || app.scrollTarget == "aufgabe-\(t.id)" }, set: { if $0 { open.insert(t.id) } else { open.remove(t.id) } })) {
                        VStack(alignment: .leading, spacing: Space.md) {
                            Text(t.grund)
                            VStack(alignment: .leading, spacing: Space.xs) { Text("So gehst Du vor").font(Fonts.smallStrong); Text(t.handgriff) }
                            VStack(alignment: .leading, spacing: Space.xs) { Text("Fundstellen").font(Fonts.smallStrong); LineList(lines: t.befunde, file: run.datei) }
                            if t.hinweis { Button("Diese Hinweise ausblenden") { Task { await app.change("hinweise", id: role, wert: t.id) } }.buttonStyle(.textLink) }
                        }
                        .fixedSize(horizontal: false, vertical: true)
                        .padding(.top, Space.md)
                    } label: {
                        HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
                            Image(systemName: t.gewicht.symbol).foregroundStyle(t.gewicht.color).accessibilityHidden(true)
                            Text(t.titel).fixedSize(horizontal: false, vertical: true)
                            if t.hinweis { Tag(text: "Hinweis") }
                        }
                    }
                    .id("aufgabe-\(t.id)")
                }
                .onChange(of: app.scrollTarget, initial: true) { _, new in
                    if let new, new.hasPrefix("aufgabe-") { open.insert(String(new.dropFirst(8))) }
                }
            }
            if run.ausgeblendet > 0 {
                HStack(spacing: Space.xs) {
                    Text("\(run.ausgeblendet) ausgeblendete Hinweise.").hint()
                    Button("Wieder zeigen") { Task { await app.change("hinweise", id: role, an: false) } }.buttonStyle(.textLink)
                }
            }
            if let diff = run.vergleich { CompareBlock(diff: diff, file: run.datei) }
        } else { Text("Noch keine Prüfung dieser Datei. Danach stehen die gefundenen Aufgaben hier.").hint() }
    }
}

struct LineList: View {
    @Environment(AppModel.self) private var app
    let lines: [Line]
    let file: String
    var body: some View {
        VStack(alignment: .leading, spacing: Space.xs) {
            ForEach(Array(lines.prefix(200).enumerated()), id: \.offset) { _, b in
                if let n = b.zeile { Button { app.show(file, line: n) } label: { Text(b.text).multilineTextAlignment(.leading) }.buttonStyle(.textLink).help("In der Dateivorschau zeigen") }
                else { Text(b.text) }
            }
        }
    }
}

struct CompareBlock: View {
    let diff: Difference
    let file: String
    var body: some View {
        SectionTitle("Seit der letzten Prüfung")
        Rows(data: [("Behoben", diff.behoben), ("Noch offen", diff.offen), ("Neu", diff.neu)], id: \.0) { part in
            if part.1.isEmpty { Text("\(part.0): 0").foregroundStyle(Ink.muted) }
            else { DisclosureGroup("\(part.0): \(part.1.count)") { LineList(lines: part.1, file: file).padding(.top, Space.sm).frame(maxWidth: .infinity, alignment: .leading) } }
        }
    }
}

/// Application and documentation side by side; the learner decides, the program does not judge.
private struct Comparison: View {
    @Environment(AppModel.self) private var app
    let view: Overview
    @State private var own = ""
    @State private var message: String?
    var body: some View {
        VStack(alignment: .leading, spacing: Space.md) {
            SectionTitle("Antrag und Dokumentation vergleichen")
            Text("Du entscheidest je Anforderung selbst, ob die Dokumentation sie erfüllt. Das Programm urteilt hier nicht.").hint()
            Button("Anforderungen aus dem Antrag holen") { Task { await fetch() } }.buttonStyle(.secondary)
            if let message { Notice(text: message) }
            if !view.abgleich.isEmpty {
                Rows(data: view.abgleich, id: \.id) { a in
                    VStack(alignment: .leading, spacing: Space.sm) {
                        HStack(alignment: .firstTextBaseline) {
                            Text(a.text).fixedSize(horizontal: false, vertical: true); Spacer()
                            Button("Entfernen") { Task { await app.change("abgleich-weg", id: a.id) } }.buttonStyle(.textLink).accessibilityLabel("Entfernen: \(a.text)")
                        }
                        Picker("Stand: \(a.text)", selection: Binding(get: { a.stand }, set: { new in Task { await app.change("abgleich-stand", id: a.id, wert: new) } })) {
                            Text("erfüllt").tag("erfuellt"); Text("teilweise").tag("teilweise"); Text("fehlt").tag("fehlt")
                        }
                        .pickerStyle(.segmented).labelsHidden().fixedSize()
                    }
                }
            }
            HStack(spacing: Space.sm) {
                InputBox(text: $own, placeholder: "Eigene Anforderung ergänzen").onSubmit(add).accessibilityLabel("Eigene Anforderung")
                Button("Hinzufügen", action: add).buttonStyle(.secondary).disabled(own.trimmingCharacters(in: .whitespaces).isEmpty)
            }
        }
        .id("abgleich")
    }
    private func add() {
        let text = own.trimmingCharacters(in: .whitespaces)
        guard !text.isEmpty else { return }
        own = ""
        Task { await app.change("abgleich-neu", wert: text) }
    }
    private func fetch() async {
        let text = await app.text(view.rollen["antrag"] ?? "")
        guard !text.isEmpty else { message = "Leg zuerst in der Phase „Antrag“ fest, welche Datei Dein Antrag ist."; return }
        struct Found: Decodable { let gefunden, neu: Int; let progress: JSON }
        guard let r: Found = try? app.core.run("requirements", ["progress": app.progress, "text": .string(text)] as JSON) else { return }
        message = r.gefunden == 0 ? "Im Antrag steht unter Überschriften wie Ziel, Anforderungen oder Ergebnis keine Aufzählung. Trag die Anforderungen unten selbst ein."
            : r.neu == 0 ? "Alle Anforderungen aus dem Antrag stehen schon in der Liste." : nil
        if r.neu > 0 { await app.keep(r.progress) }
    }
}
