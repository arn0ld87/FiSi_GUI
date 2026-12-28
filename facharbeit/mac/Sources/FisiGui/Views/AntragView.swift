import FisiGuiKit
import SwiftUI

struct AntragView: View {
    @Environment(AppModel.self) private var app

    var body: some View {
        @Bindable var model = app.antrag!
        Group {
            if let error = model.error { Detail { PageHead(title: "Antrag geführt"); Notice(text: error, isError: true) } }
            else if let blocked = model.blocked { BlockedView(path: blocked.path) }
            else if let form = model.form {
                ListDetail(selection: $model.selection) {
                    Section {
                        ForEach(form.felder) { f in
                            HStack {
                                Text("\(f.nr) \(f.titel)").font(f.gruppe ? Fonts.strong : Fonts.body).lineLimit(2).padding(.leading, f.ebene == 3 ? Space.md : 0)
                                Spacer()
                                if let n = model.check?.felder[f.nr]?.count { Text("\(n)").font(Fonts.smallStrong).foregroundStyle(Ink.strict).accessibilityLabel("\(n) Befunde") }
                            }
                            .padding(.vertical, Space.xs).tag(f.nr)
                        }
                    } footer: {
                        Text("Wird automatisch als „\(model.path)“ gespeichert. Unter „Schreiben“ kannst Du die ganze Datei bearbeiten.").hint().padding(.top, Space.sm)
                    }
                } content: {
                    if let field = form.felder.first(where: { $0.nr == model.selection }) { FieldView(model: model, form: form, field: field).id(field.nr) }
                }
            } else { Detail { Text("Formular wird geladen …").foregroundStyle(Ink.muted) } }
        }
        .task(id: app.epoch) { await model.load() }
    }
}

private struct BlockedView: View {
    @Environment(AppModel.self) private var app
    let path: String
    @State private var busy = false
    var body: some View {
        Detail {
            PageHead(title: "Antrag geführt")
            Notice(text: "Das geführte Formular kann „\(path)“ nicht sicher bearbeiten.", sub: "Deine Datei bleibt genau so, wie sie ist.")
            Text("Die Datei hat einen Aufbau, den das Formular nicht ganz versteht. Würde es sie speichern, gingen Texte oder Zahlen verloren.")
            VStack(alignment: .leading, spacing: Space.sm) {
                Text("Du hast zwei Wege:")
                Text("• Unter „Schreiben“ bearbeitest Du die Datei selbst. Dort bleibt alles erhalten.")
                Text("• Oder Du machst in einer neuen Datei weiter. Sie enthält die Texte, die das Formular lesen konnte. Die Zeitplan-Tabelle beginnt neu, denn ihre Stunden stimmen nicht sicher.")
            }
            .fixedSize(horizontal: false, vertical: true)
            HStack(spacing: Space.sm) {
                Button("In einer neuen Datei weitermachen") { Task { busy = true; await app.antrag.continueInNewFile(); busy = false } }.buttonStyle(.primary).disabled(busy)
                Button("Datei unter „Schreiben“ öffnen") { Task { await app.editor.open(path); await app.go(.write) } }.buttonStyle(.secondary)
            }
        }
    }
}

private struct FieldView: View {
    let model: AntragModel
    let form: AntragForm
    let field: AntragForm.Feld

    var body: some View {
        Detail {
            if let saver = model.saver { ConflictNotice(saver: saver) { Task { await model.reload() } } }
            PageHead(title: "\(field.nr). \(field.titel)", lede: field.gruppe ? "Dieser Abschnitt besteht aus den Unterpunkten darunter in der Liste." : "")
            if !field.gruppe {
                if !field.erwartung.isEmpty {
                    VStack(alignment: .leading, spacing: Space.sm) {
                        Text("Was hier hinein gehört").font(Fonts.section).accessibilityAddTraits(.isHeader)
                        bullets(field.erwartung)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading).framed(Space.lg)
                }
                if field.zeitplan { PlanTable(model: model, nr: field.nr) }
                else {
                    Field(label: "Dein Text", hint: "Schreib in Deinen eigenen Worten. Leer gelassene Felder meldet die Prüfung als offen.") {
                        TextBox(text: Binding(get: { if case .text(let t)? = model.values[field.nr] { t } else { "" } }, set: { model.set(field.nr, .text($0)) }), height: 200)
                    }
                }
            }
            HStack(spacing: Space.md) {
                if let saver = model.saver { SaveState(saver: saver) }
                Text(model.checking ? "Wird geprüft …" : model.check?.status ?? "").hint()
            }
            findings("Befunde in diesem Feld", field.gruppe ? form.felder.filter { $0.nr.hasPrefix("\(field.nr).") }.flatMap { model.check?.felder[$0.nr] ?? [] } : model.check?.felder[field.nr] ?? [])
            findings("Befunde zum ganzen Antrag", model.check?.felder[""] ?? [])
            if !field.prueffragen.isEmpty {
                DisclosureGroup("Fragen an Deinen Text (\(field.prueffragen.count))") { bullets(field.prueffragen).padding(.top, Space.md) }
            }
            if !field.beanstandungen.isEmpty {
                DisclosureGroup("Woran die Prüfer Deiner Kammer Anträge hier oft beanstanden (\(field.beanstandungen.count))") {
                    VStack(alignment: .leading, spacing: Space.md) {
                        if form.fremd { Text("Diese Liste wurde für FISI erhoben. Für Deinen Beruf ist sie ein Anhaltspunkt, keine Pflicht.").hint() }
                        ForEach(Array(field.beanstandungen.enumerated()), id: \.offset) { _, b in
                            VStack(alignment: .leading, spacing: 2) {
                                HStack(alignment: .firstTextBaseline, spacing: Space.sm) { Text(b.titel).font(Fonts.strong); Tag(text: b.stufe) }
                                Text(b.pruefen).fixedSize(horizontal: false, vertical: true)
                            }
                        }
                    }
                    .frame(maxWidth: .infinity, alignment: .leading).padding(.top, Space.md)
                }
            }
            if !field.beispiel.isEmpty {
                DisclosureGroup("Fiktives Beispiel ansehen") {
                    VStack(alignment: .leading, spacing: Space.md) {
                        Text("Erfundener Betrieb, erfundene Zahlen. Es zeigt Aufbau und Tiefe, nicht Deinen Text: nicht abschreiben.").hint()
                        MarkdownText(field.beispiel)
                    }
                    .padding(.top, Space.md)
                }
            }
        }
    }

    @ViewBuilder private func findings(_ title: String, _ items: [String]) -> some View {
        if !items.isEmpty { SectionTitle(title, count: "\(items.count)"); Rows(data: Array(items.enumerated()), id: \.offset) { Text($0.element).fixedSize(horizontal: false, vertical: true) } }
    }
    private func bullets(_ items: [String]) -> some View {
        ForEach(items, id: \.self) { item in
            HStack(alignment: .firstTextBaseline, spacing: Space.sm) { Text("•").foregroundStyle(Ink.muted).accessibilityHidden(true); Text(item).fixedSize(horizontal: false, vertical: true) }
        }
    }
}

struct SaveState: View {
    let saver: DocumentSaver
    var body: some View {
        Text(saver.state == .saved ? "Gespeichert" : saver.state == .dirty ? "Ungespeichert …" : "Nicht gespeichert").font(Fonts.small)
            .foregroundStyle(saver.state == .failed ? Ink.danger : Ink.muted)
    }
}

private struct PlanTable: View {
    let model: AntragModel
    let nr: String
    private var rows: [PlanRow] { if case .plan(let rows, _)? = model.values[nr] { rows } else { [] } }
    private var text: String { if case .plan(_, let text)? = model.values[nr] { text } else { "" } }

    var body: some View {
        VStack(alignment: .leading, spacing: Space.md) {
            Grid(alignment: .leading, horizontalSpacing: Space.sm, verticalSpacing: Space.sm) {
                GridRow { Text("Phase"); Text("Tätigkeiten"); Text("Stunden"); Text("") }.hint()
                ForEach(rows) { row in
                    GridRow {
                        InputBox(text: bind(row, \.phase)).frame(minWidth: 120).accessibilityLabel("Phase, \(name(row))")
                        InputBox(text: bind(row, \.taetigkeiten)).frame(minWidth: 200).accessibilityLabel("Tätigkeiten, \(name(row))")
                        InputBox(text: bind(row, \.stunden)).frame(width: 72).accessibilityLabel("Stunden, \(name(row))")
                        Button("Zeile entfernen", systemImage: "minus") { set(rows.filter { $0.id != row.id }) }.labelStyle(.iconOnly).buttonStyle(.secondary).help("Zeile entfernen").accessibilityLabel("\(name(row)) entfernen")
                    }
                }
            }
            .scrollsWhenNarrow()
            Button("Zeile hinzufügen") { set(rows + [PlanRow()]) }.buttonStyle(.secondary)
            if let sum = model.sum(rows) { Text(sum.text).font(Fonts.strong).foregroundStyle(sum.ueber ? Ink.danger : Ink.text) }
            Text("Puffer und Dokumentation zählen mit. Die Summe rechnet das Programm, im Antrag steht sie in der letzten Zeile.").hint()
        }
        .framed(Space.md)
    }
    /// Tells the rows apart for VoiceOver: number, and the phase once it has a name.
    private func name(_ row: PlanRow) -> String {
        let phase = row.phase.trimmingCharacters(in: .whitespaces)
        return "Zeile \((rows.firstIndex { $0.id == row.id } ?? 0) + 1)" + (phase.isEmpty ? "" : ", \(phase)")
    }
    private func set(_ new: [PlanRow]) { model.set(nr, .plan(new, text)) }
    private func bind(_ row: PlanRow, _ path: WritableKeyPath<PlanRow, String>) -> Binding<String> {
        Binding(get: { rows.first { $0.id == row.id }?[keyPath: path] ?? "" },
                set: { new in var all = rows; if let i = all.firstIndex(where: { $0.id == row.id }) { all[i][keyPath: path] = new; set(all) } })
    }
}
