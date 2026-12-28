import FisiGuiKit
import SwiftUI

struct PlanView: View {
    @Environment(AppModel.self) private var app

    var body: some View {
        if let view = app.overview {
            if !view.gestartet || app.intake != nil { IntakeView(view: view).id(app.epoch) } else { plan(view) }
        } else { Detail { Text("Fahrplan wird geladen …").foregroundStyle(Ink.muted) } }
    }

    private func plan(_ view: Overview) -> some View {
        let current = view.etappen.first { !$0.erledigt }
        return Detail(width: 1040) {
            if let open = view.kammer.hinweis {
                VStack(alignment: .leading, spacing: Space.sm) {
                    Notice(text: open.text, sub: open.sub)
                    // The next step right below has the same button.
                    if current?.naechster?.id != "fakt:kammerprofil" { Button(open.knopf ?? "Kammer festlegen") { app.intake = "kammerprofil" }.buttonStyle(.primary) }
                }
            }
            VStack(alignment: .leading, spacing: Space.xxl) {
                if let current, let step = current.naechster { NextStep(step: step, phase: current.key) }
                else { Notice(text: "Alle Schritte sind erledigt.", sub: "Das ist kein Urteil über Deine Prüfung. Was die Kammer erwartet, steht in ihren Vorgaben.") }
                RouteView(stations: view.strecke)
            }
            Text("Was erledigt ist, merkt sich der Projektordner.").hint()
            ViewThatFits(in: .horizontal) {
                HStack(alignment: .top, spacing: Space.section) {
                    main(view, current).frame(minWidth: 440, idealWidth: 440, maxWidth: .infinity)
                    side(view, current).frame(width: 320)
                }
                VStack(alignment: .leading, spacing: Space.lg) { main(view, current); side(view, current) }
            }
        }
    }

    private func main(_ view: Overview, _ current: Overview.Etappe?) -> some View {
        VStack(alignment: .leading, spacing: Space.lg) {
            if !view.ki.isEmpty { AiFindings(view: view) }
            if let current {
                if current.key == "abgabe", view.ki.contains(where: { $0.status == "offen" }) { Notice(text: view.kiTitel) }
                Checklist(phase: current.key, items: view.checklisten[current.key] ?? [])
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }

    private func side(_ view: Overview, _ current: Overview.Etappe?) -> some View {
        VStack(alignment: .leading, spacing: Space.lg) {
            SectionTitle("Termine")
            Rows(data: view.termine, id: \.key) { t in
                VStack(alignment: .leading, spacing: Space.xs) {
                    HStack(alignment: .firstTextBaseline) {
                        Text(t.label); Spacer()
                        Text(t.wert.isEmpty ? "offen" : t.wert).font(Fonts.strong).foregroundStyle(t.wert.isEmpty ? Ink.muted : Ink.text)
                    }
                    if t.herkunft == "quelle", let q = t.quelle, let url = URL(string: q.url) {
                        HStack(spacing: Space.xs) { Text("Vorschlag laut"); Link(q.name, destination: url).underline(); Text("(\(q.stand))") }.hint()
                    } else { Text(t.herkunft == "eigen" ? "Deine Angabe" : t.hinweis ?? "Trag den Tag ein, sobald Du ihn kennst.").hint() }
                }
            }
            VStack(alignment: .leading, spacing: Space.xs) {
                Text("Das Programm schätzt keine Frist. Was „offen“ ist, trägst Du ein.").hint()
                Button("Angaben ändern") { app.intake = "" }.buttonStyle(.textLink)
            }
            if let current { ClaudeHelp(phase: current.key) }
        }
    }
}

struct NextStep: View {
    @Environment(AppModel.self) private var app
    let step: Overview.Step
    let phase: String
    var body: some View {
        VStack(alignment: .leading, spacing: Space.md) {
            Text("Nächster Schritt").hint()
            Text(step.titel).font(Fonts.next).fixedSize(horizontal: false, vertical: true).accessibilityAddTraits(.isHeader)
            if !step.warum.isEmpty { Text(step.warum).foregroundStyle(Ink.muted).frame(maxWidth: 640, alignment: .leading) }
            Button(step.knopf) { Task { await app.perform(step, in: phase) } }.buttonStyle(.primary).padding(.top, Space.xs)
        }
    }
}

/// The whole way: one cell per phase, one segment per step.
private struct RouteView: View {
    @Environment(AppModel.self) private var app
    let stations: [Overview.Station]
    var body: some View {
        ViewThatFits(in: .horizontal) {
            columns.frame(minWidth: 660, idealWidth: 660, maxWidth: .infinity)
            Rows(data: stations, id: \.id) { s in
                Button { Task { await app.go(.phase(s.key), tool: .steps) } } label: {
                    HStack(alignment: .firstTextBaseline) {
                        Text(s.label).font(s.current ? Fonts.strong : Fonts.body)
                        Spacer(minLength: Space.sm)
                        Text([s.status, s.termin?.text ?? ""].filter { !$0.isEmpty }.joined(separator: " · ")).hint()
                    }
                    .contentShape(.rect)
                }
                .buttonStyle(.plain)
            }
        }
    }

    private var columns: some View {
        Grid(horizontalSpacing: 0, verticalSpacing: 0) {
            GridRow {
                ForEach(Array(stations.enumerated()), id: \.element.id) { i, station in
                    Button { Task { await app.go(.phase(station.key), tool: .steps) } } label: { cell(i, station) }
                        .buttonStyle(.plain)
                        .overlay(alignment: .leading) { if i > 0 { Rectangle().fill(Ink.line).frame(width: 1) } }
                        .accessibilityLabel("Phase \(i + 1), \(station.label)\(station.current ? ", aktuell" : "")")
                        .accessibilityValue("\(station.status) \(station.termin.map { "\($0.text) \($0.rest)" } ?? "")")
                }
            }
        }
        .fixedSize(horizontal: false, vertical: true)
        .framed()
    }

    private func cell(_ i: Int, _ s: Overview.Station) -> some View {
        VStack(alignment: .leading, spacing: Space.sm) {
            HStack(alignment: .firstTextBaseline, spacing: Space.xs) {
                if s.erledigt && !s.skipped { Image(systemName: "checkmark").foregroundStyle(Ink.ok) } else { Text("\(i + 1)").foregroundStyle(Ink.muted) }
                Text(s.label).font(s.current ? Fonts.strong : Fonts.body).lineLimit(1).minimumScaleFactor(0.8)
            }
            HStack(spacing: 2) {
                ForEach(Array(s.steps.enumerated()), id: \.offset) { _, done in
                    Rectangle().fill(done ? Ink.text : .clear).overlay { Rectangle().strokeBorder(done ? Ink.text : Ink.edge) }.frame(height: 6)
                }
            }
            Text(s.status).hint()
            if let t = s.termin {
                VStack(alignment: .leading, spacing: 0) {
                    Text("\(t.vorschlag ? "Vorschlag: " : "")\(t.text)").foregroundStyle(t.offen ? Ink.muted : Ink.text)
                    if !t.rest.isEmpty { Text(t.rest).font(Fonts.smallStrong) }
                }
                .font(Fonts.small)
            }
            Spacer(minLength: 0)
        }
        .padding(Space.md)
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
        .background(s.current ? Ink.raised : .clear)
        .contentShape(.rect)
    }
}

struct ClaudeHelp: View {
    @Environment(AppModel.self) private var app
    let phase: String
    var body: some View {
        let modes = (app.info.phases.first { $0.key == phase }?.modes ?? []).compactMap(app.info.mode)
        if !modes.isEmpty {
            VStack(alignment: .leading, spacing: Space.md) {
                Text("Unterstützung durch Claude").font(Fonts.section).accessibilityAddTraits(.isHeader)
                Text("Claude fragt nach, schreibt mit Dir und prüft. Entscheiden und abgeben tust Du.").hint()
                ClaudeLine()
                Flow { ForEach(modes) { m in Button(m.label) { Task { await app.go(.phase(phase), tool: .mode(m.key)) } }.help(m.purpose) } }.buttonStyle(.secondary)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .framed(Space.lg)
        }
    }
}

/// Login state of Claude Code, checked once per start.
struct ClaudeLine: View {
    @Environment(AppModel.self) private var app
    var body: some View {
        if app.info.claude != nil {
            if let s = app.claude {
                if s.connected {
                    Label("Mit Deinem Claude verbunden: \(s.via ?? "")", systemImage: "checkmark").font(Fonts.small).foregroundStyle(Ink.ok)
                    if let p = s.protection, !p.system { Text(p.text).hint() }
                }
                else {
                    VStack(alignment: .leading, spacing: Space.sm) {
                        Notice(text: "Claude ist nicht verbunden. \(s.reason ?? "")", isError: true)
                        Button("Erneut prüfen") { Task { await app.checkClaude() } }.buttonStyle(.secondary)
                    }
                }
            } else { Text("Claude-Verbindung wird geprüft …").hint() }
        }
    }
}

struct Checklist: View {
    @Environment(AppModel.self) private var app
    let phase: String
    let items: [Overview.Punkt]
    var body: some View {
        if !items.isEmpty {
            VStack(alignment: .leading, spacing: Space.md) {
                SectionTitle("Checkliste", count: "\(items.filter(\.erledigt).count) von \(items.count) abgehakt")
                Text("Diese Punkte hakst Du selbst ab. Das Prüfprogramm kann sie nicht sehen.").hint()
                Rows(data: items, id: \.id) { item in
                    Toggle(isOn: Binding(get: { item.erledigt }, set: { on in Task { await app.change("punkt", id: item.id, an: on) } })) {
                        HStack(alignment: .firstTextBaseline, spacing: Space.md) {
                            Text(item.text).fixedSize(horizontal: false, vertical: true).frame(maxWidth: .infinity, alignment: .leading).help("Wortlaut im Skill: \(item.wortlaut)")
                            Tag(text: item.stufe).help(item.warum)
                        }
                        .padding(.leading, Space.xs)
                    }
                    .toggleStyle(.checkbox)
                }
            }
            .id("checkliste")
        }
    }
}

private struct AiFindings: View {
    @Environment(AppModel.self) private var app
    let view: Overview
    var body: some View {
        SectionTitle(view.kiTitel)
        Rows(data: view.ki, id: \.index) { b in
            DisclosureGroup {
                VStack(alignment: .leading, spacing: Space.md) {
                    Text(b.ort).hint()
                    if !b.zitat.isEmpty { Text(b.zitat).foregroundStyle(Ink.muted).padding(.leading, Space.md).overlay(alignment: .leading) { Rectangle().fill(Ink.edge).frame(width: 2) } }
                    if !b.bemerkung.isEmpty { Text(b.bemerkung).hint() }
                    Text(b.hinweis)
                    Flow {
                        if b.vorhanden { Button(b.genau ? "Zur Textstelle" : b.zeile != nil ? "Zum Kapitel" : "Datei öffnen") { open(b) } }
                        if b.status == "offen" {
                            Button("Erledigt") { set(b, "erledigt") }
                            Button("Verwerfen") { set(b, "verworfen") }
                        } else { Button("Wieder öffnen") { set(b, "offen") } }
                    }
                    .buttonStyle(.secondary)
                    if !b.vorhanden { Text("Die Datei ist nicht mehr da.").hint() }
                }
                .textSelection(.enabled)
                .padding(.top, Space.md)
            } label: {
                VStack(alignment: .leading, spacing: 2) {
                    Text(b.titel).foregroundStyle(b.status == "offen" ? Ink.text : Ink.muted).fixedSize(horizontal: false, vertical: true)
                    Text("KI-Befund · \(b.art)").hint()
                }
            }
        }
    }
    private func set(_ b: Overview.KiBefund, _ status: String) { Task { await app.change("ki", id: String(b.index), wert: status) } }
    private func open(_ b: Overview.KiBefund) {
        let editable = b.datei.lowercased().hasSuffix(".md") || b.datei.lowercased().hasSuffix(".txt")
        guard editable else { app.show(b.datei, line: b.zeile ?? 1); return }
        Task { await app.editor.open(b.datei, line: b.zeile ?? 1); await app.go(.write) }
    }
}

/// The start questions. Answers go to projektakte.md; what others wrote there stays.
struct IntakeView: View {
    @Environment(AppModel.self) private var app
    let view: Overview
    @State private var values: [String: String] = [:]
    @State private var shown: [String: String] = [:]
    @State private var exams: [String] = []
    @State private var error: String?
    @State private var busy = false
    private static let keys = ["beruf", "kammerprofil", "kammer", "pruefung", "betrieb", "thema", "antragsfrist", "abgabe", "fachgespraech"]

    var body: some View {
        Detail {
            PageHead(title: view.gestartet ? "Deine Angaben" : "Wo stehst Du?",
                     lede: "Fünf kurze Fragen. Deine Kammer legst Du selbst fest, alles andere darfst Du leer lassen und später ändern. Die Antworten landen in Deiner Projektakte (projektakte.md).")
            FieldGrid {
                Field(label: "Ausbildungsberuf") {
                    Choice(label: "Ausbildungsberuf", value: text("beruf"), options: [("", "Noch nicht sicher")] + app.info.profiles.berufe.map { ($0.name, "\($0.kurz) · \($0.fachrichtung)") })
                }
                // Nothing is preselected and nothing is guessed: the learner sets the chamber, its key goes to the project file.
                Field(label: "Kammer (Pflicht)", hint: "Bestimmt Fristen, Umfang und Regeln jeder Prüfung. Steht Deine nicht in der Liste, nimm „Andere Kammer“: Dann prüft das Programm nur nach der Verordnung.") {
                    Choice(label: "Kammer (Pflicht)", value: text("kammerprofil"), options: [("", "Bitte wählen")] + chambers.map { ($0.key, app.chamberName($0.key)) })
                }
                if values["kammerprofil"] == Self.other {
                    Field(label: "Name Deiner Kammer") { InputBox(text: text("kammer"), placeholder: "Name laut Einladung oder Merkblatt") }
                }
                Field(label: "Prüfungstermin", hint: "Sommer- oder Winterprüfung, in der Du Dein Projekt abschließt.") {
                    Choice(label: "Prüfungstermin", value: text("pruefung"), options: [("", "Noch nicht sicher")] + exams.map { ($0, $0) })
                }
                Field(label: "Betrieb", hint: "Leer lassen, wenn noch keiner feststeht.") { InputBox(text: text("betrieb"), placeholder: "Name des Betriebs") }
            }
            if let note { Notice(text: note.text, sub: note.sub) }
            Field(label: "Thema", hint: "Arbeitstitel genügt. Leer lassen, wenn noch offen.") { InputBox(text: text("thema")) }
            SectionTitle("Termine, die Du schon kennst")
            FieldGrid {
                Field(label: "Antragsfrist", hint: "Leer lassen, wenn Du sie nicht kennst. Liegt für Deine Kammer eine Quelle vor, schlägt das Programm sie vor.") { DayField(value: text("antragsfrist")) }
                Field(label: "Abgabetag", hint: "Steht im Genehmigungsbescheid.") { DayField(value: text("abgabe")) }
                Field(label: "Präsentation und Fachgespräch", hint: "Steht in der Einladung.") { DayField(value: text("fachgespraech")) }
            }
            if let error { Notice(text: error, isError: true) }
            HStack(spacing: Space.sm) {
                Button("Speichern und weiter") { Task { await save() } }.buttonStyle(.primary).disabled(busy)
                if view.gestartet { Button("Abbrechen") { app.intake = nil }.buttonStyle(.secondary) }
            }
            Text("Alles bleibt in Deinem Projektordner auf diesem Gerät.").hint()
        }
        .onAppear {
            shown = Dictionary(uniqueKeysWithValues: Self.keys.map { ($0, view.fakten[$0] ?? "") })
            if !app.info.profiles.berufe.contains(where: { $0.name == shown["beruf"] }) { shown["beruf"] = "" }
            shown["kammerprofil"] = view.kammer.key      // an unknown key counts as none
            values = shown
            exams = (try? app.core.run("examOptions")) ?? []
            if let own = shown["pruefung"], !own.isEmpty, !exams.contains(own) { exams.append(own) }
        }
    }

    private static let other = "allgemein"
    /// The entry without rules of its own stands last.
    private var chambers: [Info.Kammer] { app.info.profiles.kammern.filter { $0.key != Self.other } + app.info.profiles.kammern.filter { $0.key == Self.other } }
    private func chamberFacts() throws -> [String: JSON] {
        ["profiles": try JSON(app.info.profiles), "akte": try JSON(view.fakten), "key": .string(values["kammerprofil"] ?? "")]
    }
    private var note: ChamberNotice? { (try? app.core.run("choiceNotice", JSON.object(try chamberFacts()), as: ChamberNotice?.self)) ?? nil }

    private func text(_ key: String) -> Binding<String> { Binding(get: { values[key] ?? "" }, set: { values[key] = $0 }) }

    private func save() async {
        busy = true
        defer { busy = false }
        guard values["kammerprofil"]?.isEmpty == false else { error = app.noChamber; return }
        do {
            var answers = values, ask = try chamberFacts()
            ask["eigen"] = .string(values["kammer"] ?? "")
            answers["kammer"] = try app.core.run("chamberLabel", JSON.object(ask))
            try await app.saveFacts(answers, shown: shown)
            app.intake = nil
        } catch { self.error = error.localizedDescription }
    }
}

/// An optional day; the record keeps it as "TT.MM.JJJJ".
private struct DayField: View {
    @Binding var value: String
    private static let format: DateFormatter = { let f = DateFormatter(); f.locale = Locale(identifier: "de_DE"); f.dateFormat = "dd.MM.yyyy"; f.isLenient = false; return f }()
    var body: some View {
        HStack(spacing: Space.sm) {
            if value.isEmpty { Button("Tag eintragen") { value = Self.format.string(from: .now) }.buttonStyle(.secondary) }
            else if let day = Self.format.date(from: value) {
                DatePicker("Tag", selection: Binding(get: { day }, set: { value = Self.format.string(from: $0) }), displayedComponents: .date)
                    .labelsHidden().environment(\.locale, Locale(identifier: "de_DE"))
                Button("Leeren") { value = "" }.buttonStyle(.textLink)
            } else { InputBox(text: $value) }          // written by hand in another form: shown as it is
        }
    }
}
