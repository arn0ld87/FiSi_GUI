import FisiGuiKit
import SwiftUI

/// Form and result of one local action.
struct CheckView: View {
    @Environment(AppModel.self) private var app
    @Bindable var form: CheckForm

    var body: some View {
        let action = app.info.action(form.key)
        Detail {
            PageHead(title: action?.label ?? form.key, lede: "\(action?.purpose ?? ""). Läuft auf Deinem Rechner, ohne KI und ohne Netz.")
            fields
            if form.key == "export" { exportPlan }
            HStack(spacing: Space.md) {
                Button(form.busy ? "Läuft …" : form.button) { Task { await form.run() } }.buttonStyle(.primary).disabled(form.busy).keyboardShortcut(.return)
                Text(form.fileNote).hint()
            }
            VStack(alignment: .leading, spacing: Space.lg) {
                if let error = form.error { Notice(text: error, isError: true) }
                if let q = form.question { exportQuestion(q) }
                if let r = form.result { ResultView(result: r, file: form.resultFile, after: form.after) }
            }
            .id("ergebnis")
        }
        .onAppear { form.readProfile() }
        .task(id: form.planStamp) {
            try? await Task.sleep(for: .milliseconds(200))      // not for every letter of a header text
            if !Task.isCancelled { await form.loadPlan() }
        }
        .onChange(of: form.busy) { _, busy in if !busy { app.scrollTarget = "ergebnis" } }
    }

    private func value(_ key: String) -> Binding<String> { Binding(get: { form.values[key] ?? "" }, set: { form.values[key] = $0 }) }
    private func flag(_ key: String, _ label: String, _ hint: String = "") -> some View {
        Toggle(isOn: Binding(get: { form.flags[key] ?? false }, set: { form.flags[key] = $0 })) {
            VStack(alignment: .leading, spacing: 2) { Text(label); if !hint.isEmpty { Text(hint).hint() } }.padding(.leading, Space.xs)
        }
        .toggleStyle(.checkbox)
    }
    private func input(_ label: String, _ key: String, _ placeholder: String = "", hint: String = "") -> some View {
        Field(label: label, hint: hint) { InputBox(text: value(key), placeholder: placeholder) }
    }
    private func file(_ label: String, _ key: String, _ suffix: String, _ empty: String, hint: String = "") -> some View {
        Field(label: label, hint: hint) { FileChoice(label: label, value: value(key), files: app.files(suffix), empty: empty) }
    }
    @ViewBuilder private var pages: some View {
        input("Mindestens Seiten", "min_pages", "keine Vorgabe")
        input("Höchstens Seiten", "max_pages", "keine Vorgabe", hint: form.pageRule.isEmpty ? "Nur eintragen, was Deine Kammer vorgibt." : "\(form.pageRule) Das Programm zählt nur die Hauptkapitel.")
    }

    @ViewBuilder private var fields: some View {
        switch form.key {
        case "check_antrag":
            let p = app.info.profiles, beruf = p.berufe.first { $0.key == form.values["beruf"] }
            FieldGrid {
                Field(label: "Beruf", hint: "Ohne Angabe gilt das Standardprofil. Bei unklarem Beruf hier bewusst wählen.") { Choice(label: "Beruf", value: value("beruf"), options: [("unbekannt", "Bitte eindeutigen Beruf wählen")] + p.berufe.map { ($0.key, "\($0.kurz) · \($0.fachrichtung)") }) }
                    .onChange(of: form.values["beruf"]) { _, _ in form.values["max_stunden"] = nil }
                Field(label: "Kammer", hint: "Aus Deinen Angaben. Ändern kannst Du sie links unter „Kammer“.") { Choice(label: "Kammer", value: value("kammer"), options: [("", "Noch nicht festgelegt")] + p.kammern.map { ($0.key, app.chamberName($0.key)) }).disabled(true) }
                input("Stundenrahmen", "max_stunden", beruf?.max_stunden.map { "\($0.formatted(.number.locale(Locale(identifier: "de_DE")))) (\(beruf?.fundstelle ?? ""))" } ?? "aus dem Berufsprofil", hint: "Leer lassen: Wert aus der Verordnung.")
            }
            flag("strict", "Streng prüfen", "Auch Inhalts- und Textbefunde zählen, nicht nur Rechen- und Rahmenfehler.")
        case "check_doc":
            FieldGrid { pages }
            flag("strict", "Streng prüfen", "Offene Platzhalter und mögliche Geheimnisse zählen als Befund.")
        case "check_pdf":
            FieldGrid {
                file("Markdown-Quelle", "quelle", ".md", "Ohne Quelle", hint: "Mit Quelle zusätzlich: Wortbestand und Seiten je Kapitel.")
                input("Höchstens MB", "max_mb", "keine Vorgabe")
                pages
            }
            flag("strict", "Streng prüfen", "Jeder Befund an der PDF zählt.")
        case "export": export
        default: economics
        }
    }

    @ViewBuilder private var export: some View {
        Field(label: "Format") {
            Picker("Format", selection: value("format")) { Text("PDF").tag("pdf"); Text("DOCX").tag("docx"); Text("HTML").tag("html") }.pickerStyle(.segmented).labelsHidden().fixedSize()
        }
        FieldGrid {
            file("Genehmigter Antrag", "antrag_pdf", ".pdf", "Nicht einbinden", hint: "Wird nach dem Inhaltsverzeichnis eingebunden (nur PDF).")
            file("Nachweisblatt", "nachweis_pdf", ".pdf", "Nicht einbinden", hint: "Beide Dateien lieferst Du selbst.")
        }
        flag("force", "Vorhandene Ausgabedatei ersetzen", "Die Markdown-Quelle wird nie überschrieben.")
        DisclosureGroup("Weitere Einstellungen") {
            VStack(alignment: .leading, spacing: Space.lg) {
                FieldGrid {
                    Field(label: "Deckblatt", hint: "Automatisch: sobald das Front-Matter eine Prüfnummer enthält.") { Choice(label: "Deckblatt", value: value("deckblatt"), options: [("", "Automatisch"), ("1", "Immer"), ("0", "Nie")]) }
                    Field(label: "Inhaltsverzeichnis") { Choice(label: "Inhaltsverzeichnis", value: value("toc"), options: [("", "Ja"), ("0", "Nein")]) }
                    input("Kopfzeile links", "kurztitel", "Kurztitel")
                    input("Fußzeile links", "fusstext")
                    file("Word-Formatvorlage", "reference_docx", ".docx", "Keine", hint: "Nur für DOCX.")
                }
                flag("lof", "Abbildungsverzeichnis")
                flag("lot", "Tabellenverzeichnis")
                flag("number_sections", "Überschriften nummerieren", "Nur wenn das Markdown selbst keine Nummern trägt.")
            }
            .padding(.top, Space.md)
        }
    }

    @ViewBuilder private var economics: some View {
        Field(label: "Rechnung") {
            Choice(label: "Rechnung", value: value("sub"), options: [("amort", "Amortisation"), ("kosten", "Projektkosten"), ("nwa", "Nutzwertanalyse"), ("tco", "Gesamtkosten über Jahre"), ("strom", "Stromkosten")])
        }
        switch form.values["sub"] ?? "amort" {
        case "kosten":
            Field(label: "Posten, einer je Zeile", hint: "Name:Stunden h*Satz oder Name:Betrag") { TextBox(text: value("posten"), placeholder: "Prüfling:40h*15\nFachgespräche:4h*55\nHardware:1890", mono: true) }
        case "nwa": input("Punkteskala", "skala", "1-10", hint: "Die CSV-Datei wählst Du oben: Kriterium;Gewicht;Alternative1;Alternative2;…")
        case "tco":
            input("Jahre", "jahre", "5")
            Field(label: "Alternativen, eine je Zeile") { TextBox(text: value("alternativen"), placeholder: "A:einmalig=5000,jaehrlich=1200\nB:einmalig=0,jaehrlich=2400", mono: true) }
        case "strom": FieldGrid { input("Leistung (Watt)", "watt", "180"); input("Preis je kWh (€)", "preis", "0,32"); input("Stunden im Jahr", "stunden", "8760") }
        default:
            FieldGrid {
                input("Investition (€)", "investition", "3.710"); input("Einsparung je Periode (€)", "einsparung", "385")
                input("Laufende Zusatzkosten (€)", "laufend", "0"); input("Periode", "periode", "Monat")
            }
        }
        Text("Zahlen in deutscher Schreibweise: 1.890 und 1.890,50 sind Tausender, 14,02 ist eine Dezimalzahl.").hint()
    }

    @ViewBuilder private var exportPlan: some View {
        if let plan = form.plan {
            VStack(alignment: .leading, spacing: Space.md) {
                SectionTitle("Was gebaut wird")
                Text("Ziel: \(plan.ziel)").hint().textSelection(.enabled)
                Rows(data: plan.teile, id: \.teil) { t in
                    HStack(alignment: .firstTextBaseline, spacing: Space.md) {
                        Text(t.teil).frame(width: 176, alignment: .leading)
                        Text(t.text).foregroundStyle(t.zustand == "dabei" ? Ink.text : Ink.muted).textSelection(.enabled)
                        Spacer(minLength: 0)
                    }
                    .accessibilityElement(children: .combine)
                }
                if let state = plan.stand { ExportStateView(state: state, pages: false) }
            }
        } else if !form.planError.isEmpty { Notice(text: form.planError, isError: true) }
    }

    private func exportQuestion(_ q: ExportQuestion) -> some View {
        VStack(alignment: .leading, spacing: Space.md) {
            Notice(text: q.titel, sub: q.sub)
            if !q.ki.isEmpty { Notice(text: q.ki) }
            Flow {
                Button("Erst prüfen") { Task { await app.open(.action(q.pruefung)) } }
                Button("Trotzdem exportieren") { Task { await form.run(confirmed: true) } }
            }
            .buttonStyle(.secondary)
        }
    }
}

/// Whether the built file still fits its inputs, the pages of its parts, and a way to open it.
struct ExportStateView: View {
    @Environment(AppModel.self) private var app
    let state: ExportState
    var pages = true
    var body: some View {
        VStack(alignment: .leading, spacing: Space.md) {
            if !state.hinweis.isEmpty { Notice(text: state.hinweis, isError: true) }
            Notice(text: state.titel, sub: state.sub, isError: state.stand == "veraltet")
            if pages, !state.bereiche.isEmpty {
                Rows(data: state.bereiche, id: \.label) { b in HStack { Text(b.label); Spacer(); Text(b.wert).hint() } }
            }
            if state.stand != "fehlt", state.datei.hasSuffix(".pdf") {
                Button("PDF öffnen") { NSWorkspace.shared.open(URL(fileURLWithPath: app.info.project_dir).appending(path: state.datei)) }.buttonStyle(.secondary)
            }
        }
    }
}

struct ResultView: View {
    @Environment(AppModel.self) private var app
    let result: CheckResult
    let file: String
    var after: AfterRun?
    @State private var filter: Weight?

    var body: some View {
        VStack(alignment: .leading, spacing: Space.lg) {
            HStack(alignment: .top, spacing: Space.md) {
                Image(systemName: symbol.0).foregroundStyle(symbol.1).font(.system(size: 20)).accessibilityHidden(true)
                VStack(alignment: .leading, spacing: Space.xs) {
                    Text(result.titel).font(Fonts.result).accessibilityAddTraits(.isHeader)
                    if !result.sub.isEmpty { Text(result.sub).foregroundStyle(Ink.muted) }
                }
                Spacer(minLength: 0)
            }
            .framed(Space.lg)
            if let after, let n = after.aufgaben {
                HStack(spacing: Space.md) {
                    Text(n == 0 ? "Im Fahrplan steht dazu keine offene Aufgabe." : "\(n) \(n == 1 ? "Aufgabe steht" : "Aufgaben stehen") jetzt im Fahrplan.")
                    Button("Aufgaben zeigen") { Task { await app.go(.phase(after.etappe), tool: .steps) } }.buttonStyle(.textLink)
                }
            }
            if !result.grundlage.isEmpty { Text("Grundlage: \(result.grundlage)").hint().fixedSize(horizontal: false, vertical: true) }
            if let w = result.warnung { Notice(text: w.text, sub: w.sub) }
            if let state = result.ausgabe { ExportStateView(state: state) }
            ForEach(result.hinweise, id: \.self) { Notice(text: $0) }
            if !result.kennzahlen.isEmpty { numbers }
            if !result.befunde.isEmpty { findings }
            if let diff = after?.vergleich { CompareBlock(diff: diff, file: file) }
            if !result.phasen.isEmpty {
                SectionTitle("Zeitplan aus dem Antrag")
                Rows(data: Array(result.phasen.enumerated()), id: \.offset) { p in
                    HStack(alignment: .firstTextBaseline) { Text(p.element.text); Spacer(); Text(p.element.stunden).font(Fonts.strong) }
                }
            }
            if !result.stichworte.isEmpty {
                SectionTitle("Stichworte")
                Rows(data: result.stichworte, id: \.label) { p in HStack { Text(p.label); Spacer(); Text(p.wert).hint() } }
            }
            if !result.text.isEmpty { MarkdownText(result.text) }
            if !result.roh.isEmpty { CodeBlock(text: result.roh) }
            DisclosureGroup("Prüfvermerk") {
                Rows(data: result.vermerk, id: \.label) { p in
                    HStack(alignment: .firstTextBaseline, spacing: Space.md) { Text(p.label).hint().frame(width: 112, alignment: .leading); Text(p.wert).textSelection(.enabled) }
                }
                .padding(.top, Space.md)
            }
            DisclosureGroup("Technische Details") { CodeBlock(text: result.technik).padding(.top, Space.md) }
        }
    }

    /// A filter chosen for an earlier result counts only if this one has such findings.
    private var active: Weight? { result.filter.contains { $0.gewicht == filter } ? filter : nil }

    private var symbol: (String, Color) {
        switch result.zustand {
        case "ok": ("checkmark", Ink.ok)
        case "none": ("minus", Ink.muted)
        case "immer": (Weight.immer.symbol, Weight.immer.color)
        case "strict": (Weight.strict.symbol, Weight.strict.color)
        default: (Weight.hinweis.symbol, Weight.hinweis.color)
        }
    }

    private var numbers: some View {
        LazyVGrid(columns: [GridItem(.adaptive(minimum: 144), spacing: Space.md, alignment: .topLeading)], alignment: .leading, spacing: Space.md) {
            ForEach(result.kennzahlen, id: \.label) { k in
                VStack(alignment: .leading, spacing: 2) {
                    Text(k.label).hint()
                    Text(k.wert).font(Fonts.result)
                    if !k.zusatz.isEmpty { Text(k.zusatz).hint() }
                }
                .accessibilityElement(children: .combine)
            }
        }
        .framed(Space.lg)
    }

    @ViewBuilder private var findings: some View {
        SectionTitle("Befunde")
        if result.filter.count > 1 {
            Picker("Befunde filtern", selection: Binding(get: { active }, set: { filter = $0 })) {
                Text("Alle \(result.befunde.count)").tag(Weight?.none)
                ForEach(result.filter, id: \.gewicht) { Text($0.label).tag(Optional($0.gewicht)) }
            }
            .pickerStyle(.segmented).labelsHidden().fixedSize()
        }
        let list = result.befunde.enumerated().filter { active == nil || $0.element.gewicht == active }
        Rows(data: list, id: \.offset) { item in
            let b = item.element
            HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
                Image(systemName: b.gewicht.symbol).foregroundStyle(b.gewicht.color).accessibilityLabel(b.art)
                VStack(alignment: .leading, spacing: Space.xs) {
                    Text(b.befund).fixedSize(horizontal: false, vertical: true)
                    if !b.stelle.isEmpty { Text(b.stelle).font(Fonts.mono).foregroundStyle(Ink.muted).lineLimit(3) }
                    ForEach(b.zusatz, id: \.self) { Text($0).hint().fixedSize(horizontal: false, vertical: true) }
                    Text([b.art, b.stufe, b.regel].filter { !$0.isEmpty }.joined(separator: " · ")).font(Fonts.tiny).foregroundStyle(Ink.muted)
                }
                .textSelection(.enabled)
                Spacer(minLength: Space.md)
                if let line = b.zeile { Button("Zeile \(line)") { app.show(file, line: line) }.buttonStyle(.textLink).help("In der Dateivorschau zeigen").fixedSize() }
            }
        }
    }
}
