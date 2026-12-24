import Charts
import FisiGuiKit
import SwiftUI

struct CalcView: View {
    @Environment(AppModel.self) private var app

    var body: some View {
        @Bindable var app = app
        ListDetail(selection: Binding<CalcModel.Kind?>(get: { app.calc.kind }, set: { if let k = $0 { app.calc.kind = k; app.calc.taken = nil } })) {
            ForEach(CalcModel.Kind.allCases) { k in ListRow(title: k.title, sub: k.sub, symbol: "function").tag(k) }
        } content: {
            Detail(width: 960) {
                PageHead(title: app.calc.kind.title, lede: app.calc.kind.sub)
                Text("Die Zahlen rechnet das Prüfskript nach. Die Annahmen dahinter musst Du in der Doku begründen und belegen.").hint()
                input
                output
            }
            .id(app.calc.kind)
        }
        .task(id: app.calc.input) { await app.calc.run(app) }
    }

    private func field(_ key: String) -> Binding<String> {
        Binding(get: { app.calc.fields[app.calc.kind]?[key] ?? "" }, set: { app.calc.fields[app.calc.kind]?[key] = $0 })
    }

    @ViewBuilder private var input: some View {
        switch app.calc.kind {
        case .amort:
            FieldGrid {
                SliderField(label: "Investition", unit: "€", text: field("investition"), range: 0...50000, step: 10, hint: "Einmalige Kosten des Projekts")
                SliderField(label: "Einsparung je Periode", unit: "€", text: field("einsparung"), range: 0...5000, step: 5)
                SliderField(label: "Laufende Zusatzkosten je Periode", unit: "€", text: field("laufend"), range: 0...2000, step: 1, hint: "zum Beispiel Lizenz, Strom, Wartung")
                Field(label: "Periode") { Choice(label: "Periode", value: field("periode"), options: ["Monat", "Quartal", "Jahr"].map { ($0, $0) }) }
            }
        case .strom:
            FieldGrid {
                SliderField(label: "Leistung", unit: "W", text: field("watt"), range: 1...2000, step: 1)
                SliderField(label: "Preis je kWh", unit: "€", text: field("preis"), range: 0.05...0.8, step: 0.01, hint: "Preis aus der Stromrechnung des Betriebs; netto oder brutto einheitlich")
                SliderField(label: "Betriebsstunden im Jahr", unit: "h", text: field("stunden"), range: 1...8760, step: 1, hint: "Dauerbetrieb: 8760")
            }
        case .kosten: costs
        case .nwa: benefit
        }
    }

    private var costs: some View {
        @Bindable var calc = app.calc
        return VStack(alignment: .leading, spacing: Space.md) {
            Grid(alignment: .leading, horizontalSpacing: Space.sm, verticalSpacing: Space.sm) {
                GridRow { Text("Posten"); Text("Art"); Text("Stunden"); Text("Satz (€)"); Text("Betrag (€)"); Text("") }.hint()
                ForEach($calc.posten) { $p in
                    GridRow {
                        InputBox(text: $p.name).frame(minWidth: 140).accessibilityLabel("Posten")
                        Picker("Art", selection: $p.art) { Text("Stunden × Satz").tag("stunden"); Text("Betrag").tag("betrag") }.labelsHidden().fixedSize()
                        InputBox(text: $p.menge).frame(width: 80).disabled(p.art != "stunden").opacity(p.art == "stunden" ? 1 : 0.4).accessibilityLabel("Stunden")
                        InputBox(text: $p.satz).frame(width: 80).disabled(p.art != "stunden").opacity(p.art == "stunden" ? 1 : 0.4).accessibilityLabel("Satz")
                        InputBox(text: $p.betrag).frame(width: 96).disabled(p.art != "betrag").opacity(p.art == "betrag" ? 1 : 0.4).accessibilityLabel("Betrag")
                        remove(calc.posten.count) { calc.posten.removeAll { $0.id == p.id } }
                    }
                }
            }
            .scrollsWhenNarrow()
            Button("Zeile hinzufügen") { calc.posten.append(.init()) }.buttonStyle(.secondary)
            Text("Kalkulatorische Sätze mit Quelle angeben.").hint()
        }
        .framed(Space.md)
    }

    private var benefit: some View {
        @Bindable var calc = app.calc
        return VStack(alignment: .leading, spacing: Space.md) {
            Grid(alignment: .leading, horizontalSpacing: Space.sm, verticalSpacing: Space.sm) {
                GridRow {
                    Text("Kriterium").hint(); Text("Gewicht (%)").hint()
                    ForEach(calc.alternativen.indices, id: \.self) { i in InputBox(text: $calc.alternativen[i], placeholder: "Alternative \(i + 1)").frame(minWidth: 120).accessibilityLabel("Name Alternative \(i + 1)") }
                    Text("")
                }
                ForEach($calc.kriterien) { $k in
                    GridRow {
                        InputBox(text: $k.name).frame(minWidth: 160).accessibilityLabel("Kriterium")
                        InputBox(text: $k.gewicht).frame(width: 88).accessibilityLabel("Gewicht")
                        ForEach(k.punkte.indices, id: \.self) { i in InputBox(text: $k.punkte[i]).accessibilityLabel("Punkte für \(calc.alternativen[i])") }
                        remove(calc.kriterien.count) { calc.kriterien.removeAll { $0.id == k.id } }
                    }
                }
            }
            .scrollsWhenNarrow()
            Button("Zeile hinzufügen") { calc.kriterien.append(.init()) }.buttonStyle(.secondary)
            Text("Die Gewichte müssen zusammen 100 % ergeben, jedes größer als 0. Punkte von 1 (schlecht) bis 10 (sehr gut). Beides begründest Du in der Doku selbst.").hint()
        }
        .framed(Space.md)
    }

    private func remove(_ count: Int, _ action: @escaping () -> Void) -> some View {
        Button("Zeile entfernen", systemImage: "minus", action: action).labelStyle(.iconOnly).buttonStyle(.secondary).disabled(count < 2).help("Zeile entfernen")
    }

    @ViewBuilder private var output: some View {
        let calc = app.calc
        if let problem = calc.problem { Notice(text: problem, isError: true) }
        else if let r = calc.result {
            VStack(alignment: .leading, spacing: Space.lg) {
                if let k = r.kopf { VStack(alignment: .leading, spacing: 2) { Text(k.label).hint(); Text(k.wert).font(Fonts.page) }.accessibilityElement(children: .combine) }
                if !r.balken.isEmpty { chart(r.balken) }
                MarkdownText(r.text)
                Flow {
                    Button("Tabelle kopieren") { app.copy(r.tabelle, "Tabelle kopiert") }
                    Button("Als „\(calc.kind.file)“ speichern") { Task { await calc.save(app, as: calc.kind.file) } }
                }
                .buttonStyle(.secondary)
                if let taken = calc.taken {
                    VStack(alignment: .leading, spacing: Space.md) {
                        Notice(text: "„\(taken.name)“ gibt es schon.", sub: "Ersetzen oder unter anderem Namen speichern?")
                        InputBox(text: Binding(get: { calc.taken?.suggestion ?? "" }, set: { calc.taken?.suggestion = $0 })).accessibilityLabel("Neuer Dateiname").frame(maxWidth: 320)
                        Flow {
                            Button("Unter anderem Namen speichern") { Task { await calc.save(app, as: calc.taken?.suggestion ?? "") } }
                            Button("Ersetzen") { Task { await calc.save(app, as: taken.name, replace: true) } }
                            Button("Abbrechen") { calc.taken = nil }
                        }
                        .buttonStyle(.secondary)
                    }
                }
            }
        } else { Text("Wird gerechnet …").hint() }
    }

    /// Neutral bars; only a balance that has turned positive is green.
    private func chart(_ bars: [CalcResult.Balken]) -> some View {
        let balance = bars.contains { $0.value < 0 }
        let every = max(1, Int((Double(bars.count) / 12).rounded(.up)))
        return Chart(Array(bars.enumerated()), id: \.offset) { i, b in
            BarMark(x: .value("Reihe", String(i)), y: .value("Wert", b.value), width: .ratio(0.7)).foregroundStyle(balance && b.value >= 0 ? Ink.ok : Ink.muted)
                .accessibilityLabel(b.label).accessibilityValue(b.value.formatted(.number.locale(Locale(identifier: "de_DE"))))
        }
        .chartXAxis {
            AxisMarks { v in
                if let s = v.as(String.self), let i = Int(s), i % every == 0, i < bars.count { AxisValueLabel { Text(bars[i].label).font(Fonts.tiny).foregroundStyle(Ink.muted) } }
            }
        }
        .chartYAxis {
            AxisMarks(position: .leading) { v in
                AxisGridLine().foregroundStyle(Ink.line)
                AxisValueLabel { if let n = v.as(Double.self) { Text(n.formatted(.number.locale(Locale(identifier: "de_DE")))).font(Fonts.tiny).foregroundStyle(Ink.muted) } }
            }
        }
        .frame(height: 220)
        .accessibilityLabel(app.calc.kind.chart)
    }
}

/// Typed number and slider for the same value.
private struct SliderField: View {
    let label, unit: String
    @Binding var text: String
    let range: ClosedRange<Double>
    let step: Double
    var hint = ""
    var body: some View {
        // The slider follows plain numbers; what counts is always the text, read by the shared parser.
        let number = Double(text.replacingOccurrences(of: ".", with: "").replacingOccurrences(of: ",", with: "."))
        Field(label: "\(label) (\(unit))", hint: hint) {
            HStack(spacing: Space.md) {
                Slider(value: Binding(get: { min(max(number ?? range.lowerBound, range.lowerBound), range.upperBound) }, set: { v in
                    let rounded = (v / step).rounded() * step
                    text = step < 1 ? String(format: "%.2f", rounded).replacingOccurrences(of: ".", with: ",") : String(Int(rounded))
                }), in: range)
                InputBox(text: $text, isWrong: number == nil).frame(width: 88)
            }
        }
    }
}
