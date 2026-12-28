import FisiGuiKit
import SwiftUI

// MARK: Buttons

struct PrimaryButton: ButtonStyle {
    @Environment(\.isEnabled) private var enabled
    @Environment(\.accessibilityReduceMotion) private var calm
    @State private var hover = false
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(Fonts.strong)
            .foregroundStyle(enabled ? Ink.onAccent : Ink.muted)
            .padding(.horizontal, Space.lg)
            .frame(minHeight: Space.section)
            .background(!enabled ? Ink.raised : configuration.isPressed ? Ink.accentPress : hover ? Ink.accentStrong : Ink.accent, in: .rect(cornerRadius: Radius.control))
            .scaleEffect(configuration.isPressed && !calm ? 0.97 : 1)
            .contentShape(.rect)
            .onHover { hover = $0 }
    }
}

struct PlainButton: ButtonStyle {
    @Environment(\.isEnabled) private var enabled
    @State private var hover = false
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(Fonts.body)
            .foregroundStyle(enabled ? Ink.text : Ink.muted)
            .padding(.horizontal, Space.md)
            .frame(minHeight: Space.section)
            .background(configuration.isPressed || (hover && enabled) ? Ink.raised : .clear, in: .rect(cornerRadius: Radius.control))
            .overlay { RoundedRectangle(cornerRadius: Radius.control).strokeBorder(Ink.edge.opacity(enabled ? 1 : 0.5)) }
            .contentShape(.rect)
            .onHover { hover = $0 }
    }
}

struct LinkButton: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .underline(color: Ink.accent)
            .foregroundStyle(configuration.isPressed ? Ink.accent : Ink.text)
            .contentShape(.rect)
    }
}

extension ButtonStyle where Self == PrimaryButton { static var primary: PrimaryButton { .init() } }
extension ButtonStyle where Self == PlainButton { static var secondary: PlainButton { .init() } }
extension ButtonStyle where Self == LinkButton { static var textLink: LinkButton { .init() } }

// MARK: Surfaces

extension View {
    /// The one frame of the design: line, panel, no radius.
    /// A table wider than the page scrolls on its own; the page never does.
    func scrollsWhenNarrow() -> some View {
        ViewThatFits(in: .horizontal) {
            self
            ScrollView(.horizontal) { self }
        }
    }
    func framed(_ padding: CGFloat = 0) -> some View {
        self.padding(padding).background(Ink.panel).overlay { Rectangle().strokeBorder(Ink.line) }
    }
    func hint() -> some View { font(Fonts.small).foregroundStyle(Ink.muted) }
}

/// Rows in one frame, separated by lines.
struct Rows<Data: RandomAccessCollection, ID: Hashable, Row: View>: View {
    let data: Data
    let id: KeyPath<Data.Element, ID>
    @ViewBuilder let row: (Data.Element) -> Row
    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            ForEach(Array(data.enumerated()), id: (\EnumeratedSequence<Data>.Element.element).appending(path: id)) { index, item in
                if index > 0 { Rectangle().fill(Ink.line).frame(height: 1) }
                row(item).padding(Space.md).frame(maxWidth: .infinity, alignment: .leading)
            }
        }
        .framed()
    }
}

struct Notice: View {
    var text: String
    var sub = ""
    var isError = false
    var body: some View {
        HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
            Image(systemName: isError ? "exclamationmark.octagon" : "info.circle").foregroundStyle(isError ? Ink.danger : Ink.muted)
                .accessibilityLabel(isError ? "Fehler" : "Hinweis")
            VStack(alignment: .leading, spacing: Space.xs) {
                Text(text)
                if !sub.isEmpty { Text(sub).hint() }
            }
            Spacer(minLength: 0)
        }
        .framed(Space.md)
        .textSelection(.enabled)
        .accessibilityElement(children: .combine)
    }
}

struct Tag: View {
    let text: String
    var body: some View {
        Text(text).font(Fonts.tiny).foregroundStyle(Ink.muted).lineLimit(1).fixedSize()
            .padding(.horizontal, Space.xs)
            .overlay { Rectangle().strokeBorder(Ink.edge) }
    }
}

struct SectionTitle: View {
    let text: String
    var count = ""
    init(_ text: String, count: String = "") { (self.text, self.count) = (text, count) }
    var body: some View {
        HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
            Text(text).font(Fonts.section).accessibilityAddTraits(.isHeader)
            if !count.isEmpty { Text(count).hint() }
        }
        .padding(.top, Space.lg)
    }
}

struct PageHead: View {
    let title: String
    var lede = ""
    var body: some View {
        VStack(alignment: .leading, spacing: Space.xs) {
            Text(title).font(Fonts.page).accessibilityAddTraits(.isHeader)
            if !lede.isEmpty { Text(lede).foregroundStyle(Ink.muted) }
        }
    }
}

// MARK: Layout

/// The scrolling content of a page: one column, blocks 16 pt apart.
struct Detail<Content: View>: View {
    @Environment(AppModel.self) private var app
    var width: CGFloat = 800
    @ViewBuilder let content: Content
    var body: some View {
        ScrollViewReader { proxy in
            ScrollView {
                VStack(alignment: .leading, spacing: Space.lg) { content }
                    .frame(maxWidth: width, alignment: .leading)
                    .padding(Space.xxl)
                    .frame(maxWidth: .infinity, alignment: .leading)
            }
            .background(Ink.paper)
            .task(id: app.scrollTarget) {
                guard let id = app.scrollTarget else { return }
                try? await Task.sleep(for: .milliseconds(150))      // the page has to be there first
                proxy.scrollTo(id, anchor: .top)
                app.scrollTarget = nil
            }
        }
    }
}

/// List on the left, content on the right.
struct ListDetail<Selection: Hashable, Rows: View, Content: View>: View {
    @Binding var selection: Selection?
    @ViewBuilder let rows: Rows
    @ViewBuilder let content: Content
    var body: some View {
        HStack(spacing: 0) {
            List(selection: $selection) { rows }
                .listStyle(.sidebar)
                .scrollContentBackground(.hidden)
                .background(Ink.panel)
                .frame(width: 264)
            Rectangle().fill(Ink.line).frame(width: 1)
            content.frame(maxWidth: .infinity, maxHeight: .infinity)
        }
    }
}

struct ListRow: View {
    let title: String
    var sub = ""
    var symbol = "doc"
    var body: some View {
        Label {
            VStack(alignment: .leading, spacing: 2) {
                Text(title).font(Fonts.body).foregroundStyle(Ink.text).lineLimit(2)
                if !sub.isEmpty { Text(sub).font(Fonts.tiny).foregroundStyle(Ink.muted).lineLimit(2) }
            }
        } icon: { Image(systemName: symbol) }
        .padding(.vertical, Space.xs)
        .help(sub)
    }
}

/// Wraps buttons and tags onto the next line.
struct Flow: Layout {
    var spacing: CGFloat = Space.sm
    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        place(subviews, width: proposal.width ?? .infinity).size
    }
    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        for (view, point) in zip(subviews, place(subviews, width: bounds.width).points) {
            view.place(at: CGPoint(x: bounds.minX + point.x, y: bounds.minY + point.y), proposal: .unspecified)
        }
    }
    private func place(_ views: Subviews, width: CGFloat) -> (points: [CGPoint], size: CGSize) {
        var points: [CGPoint] = [], x: CGFloat = 0, y: CGFloat = 0, row: CGFloat = 0, widest: CGFloat = 0
        for view in views {
            let size = view.sizeThatFits(.unspecified)
            if x > 0, x + size.width > width { x = 0; y += row + spacing; row = 0 }
            points.append(CGPoint(x: x, y: y))
            x += size.width + spacing
            row = max(row, size.height)
            widest = max(widest, x - spacing)
        }
        return (points, CGSize(width: widest, height: y + row))
    }
}

// MARK: Forms

struct Field<Control: View>: View {
    let label: String
    var hint = ""
    @ViewBuilder let control: Control
    var body: some View {
        VStack(alignment: .leading, spacing: Space.xs) {
            Text(label).font(Fonts.smallStrong).accessibilityHidden(true)
            control.accessibilityLabel(label).accessibilityHint(hint)
            if !hint.isEmpty { Text(hint).hint().fixedSize(horizontal: false, vertical: true) }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

struct InputBox: View {
    @Binding var text: String
    var placeholder = ""
    var isWrong = false
    @FocusState private var focused: Bool
    var body: some View {
        TextField("", text: $text, prompt: Text(placeholder).foregroundStyle(Ink.muted))
            .textFieldStyle(.plain)
            .focused($focused)
            .padding(.horizontal, Space.sm)
            .frame(height: Space.section)
            .background(Ink.paper, in: .rect(cornerRadius: Radius.control))
            .overlay { RoundedRectangle(cornerRadius: Radius.control).strokeBorder(isWrong ? Ink.danger : focused ? Ink.accent : Ink.edge, lineWidth: focused ? 2 : 1) }
    }
}

struct TextBox: View {
    @Binding var text: String
    var placeholder = ""
    var height: CGFloat = 96
    var mono = false
    @FocusState private var focused: Bool
    var body: some View {
        TextEditor(text: $text)
            .font(mono ? Fonts.mono : Fonts.body)
            .scrollContentBackground(.hidden)
            .focused($focused)
            .padding(Space.xs)
            .frame(minHeight: height)
            .background(alignment: .topLeading) {
                if text.isEmpty { Text(placeholder).foregroundStyle(Ink.muted).padding(.horizontal, Space.sm).padding(.vertical, Space.xs).allowsHitTesting(false) }
            }
            .background(Ink.paper, in: .rect(cornerRadius: Radius.control))
            .overlay { RoundedRectangle(cornerRadius: Radius.control).strokeBorder(focused ? Ink.accent : Ink.edge, lineWidth: focused ? 2 : 1) }
    }
}

/// Two columns that become one when the page is narrow.
struct FieldGrid<Content: View>: View {
    @ViewBuilder let content: Content
    var body: some View {
        LazyVGrid(columns: [GridItem(.adaptive(minimum: 240), spacing: Space.lg, alignment: .topLeading)], alignment: .leading, spacing: Space.lg) { content }
    }
}

struct Choice: View {
    let label: String
    @Binding var value: String
    let options: [(String, String)]
    var body: some View {
        Picker(label, selection: $value) { ForEach(options, id: \.0) { Text($0.1).tag($0.0) } }
            .labelsHidden()
            .frame(maxWidth: .infinity, alignment: .leading)
    }
}

struct FileChoice: View {
    let label: String
    @Binding var value: String
    let files: [String]
    let empty: String
    var body: some View { Choice(label: label, value: $value, options: [("", empty)] + files.map { ($0, $0) }) }
}

struct CodeBlock: View {
    let text: String
    var body: some View {
        ScrollView(.horizontal) { Text(text).font(Fonts.mono).textSelection(.enabled).padding(Space.md) }
            .frame(maxWidth: .infinity, alignment: .leading)
            .framed()
    }
}

/// Which text wins after someone else changed the file: both are named, compared, and can be kept as a copy first.
struct ConflictNotice: View {
    @Environment(AppModel.self) private var app
    let saver: DocumentSaver
    let reload: () -> Void
    @State private var kept: [String] = []
    var body: some View {
        if let conflict = saver.conflict {
            VStack(alignment: .leading, spacing: Space.md) {
                Notice(text: conflict.message, sub: conflict.theirs == nil
                    ? "Die Datei \(saver.path) gibt es nicht mehr. Dein Text steht nur noch hier und ist nicht gespeichert."
                    : "Es gibt zwei Fassungen: den Dateistand von \(saver.path) und Deinen Text hier, der noch nicht gespeichert ist. Was Du nicht wählst, ist danach weg, außer Du sicherst es vorher als Kopie.",
                    isError: true)
                if conflict.theirs != nil { differences(conflict.lines) }
                Flow {
                    if conflict.theirs != nil { Button("Dateistand als Kopie sichern") { keep(.theirs) } }
                    Button("Meinen Text als Kopie sichern") { keep(.mine) }
                }
                .buttonStyle(.secondary)
                ForEach(kept, id: \.self) { Text("Gesichert als \($0)").hint().textSelection(.enabled) }
                Flow {
                    Button("Mit meinem Text weiter") { Task { await saver.keepMine() } }
                    if conflict.theirs != nil { Button("Mit dem Dateistand weiter", action: reload) }
                }
                .buttonStyle(.secondary)
            }
        } else if let failure = saver.failure {
            Notice(text: "Nicht gespeichert: \(failure)", sub: "Dein Text bleibt hier stehen.", isError: true)
        }
    }

    private func keep(_ side: DocumentSaver.Side) {
        Task {
            do {
                let name = try await saver.keepCopy(side)
                kept.append(name)
                app.say("Gesichert als \(name)")
                await app.reloadFilesOrSay()
            } catch { app.say(error.localizedDescription) }
        }
    }

    private func differences(_ lines: [DiffLine]) -> some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 2) {
                ForEach(Array(lines.enumerated()), id: \.offset) { _, line in
                    HStack(alignment: .firstTextBaseline, spacing: Space.md) {
                        Text(label(line.kind)).hint().frame(width: 104, alignment: .leading)
                        Text(line.text.isEmpty ? "(leere Zeile)" : line.text).font(line.kind == .gap ? Fonts.small : Fonts.mono)
                            .foregroundStyle(line.kind == .mine || line.kind == .theirs ? Ink.text : Ink.muted).textSelection(.enabled)
                        Spacer(minLength: 0)
                    }
                    .accessibilityElement(children: .combine)
                }
            }
            .padding(Space.md)
        }
        .frame(maxHeight: 220)
        .background(Ink.panel)
        .overlay { Rectangle().strokeBorder(Ink.line) }
        .accessibilityLabel("Unterschiede zwischen Dateistand und Deinem Text")
    }

    private func label(_ kind: DiffLine.Kind) -> String {
        switch kind { case .theirs: "Nur Dateistand"; case .mine: "Nur mein Text"; case .same, .gap: "Gleich" }
    }
}
