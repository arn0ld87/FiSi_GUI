import SwiftUI

/// Markdown as native text blocks: headings, lists, tables, code, quotes. Covers what the skill and the answers use.
struct MarkdownText: View {
    private let blocks: [Block]

    /// `skipTitle`: the page already shows this title, so a first heading with the same words is left out.
    init(_ text: String, skipTitle: String = "") {
        var parsed = Block.parse(text)
        if case .heading(_, let first)? = parsed.first, first == skipTitle { parsed.removeFirst() }
        blocks = parsed
    }

    var body: some View {
        VStack(alignment: .leading, spacing: Space.md) {
            ForEach(Array(blocks.enumerated()), id: \.offset) { _, block in view(block) }
        }
        .textSelection(.enabled)
        .frame(maxWidth: .infinity, alignment: .leading)
    }

    @ViewBuilder private func view(_ block: Block) -> some View {
        switch block {
        case .heading(let level, let text):
            Text(inline(text)).font(level == 1 ? Fonts.result : level == 2 ? Fonts.section : Fonts.strong)
                .padding(.top, level < 3 ? Space.sm : 0).accessibilityAddTraits(.isHeader)
        case .paragraph(let text): Text(inline(text)).lineSpacing(3)
        case .item(let depth, let marker, let text):
            HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
                if marker == "[x]" || marker == "[ ]" {
                    Image(systemName: marker == "[x]" ? "checkmark.square" : "square").foregroundStyle(Ink.muted).accessibilityLabel(marker == "[x]" ? "erledigt" : "offen")
                } else { Text(marker).foregroundStyle(Ink.muted).frame(minWidth: 12, alignment: .trailing) }
                Text(inline(text)).lineSpacing(3)
            }
            .padding(.leading, CGFloat(depth) * Space.lg)
            .padding(.vertical, -Space.xs / 2)
        case .code(let text): CodeBlock(text: text)
        case .quote(let text):
            Text(inline(text)).lineSpacing(3).foregroundStyle(Ink.muted).padding(.leading, Space.md)
                .overlay(alignment: .leading) { Rectangle().fill(Ink.edge).frame(width: 2) }
        case .rule: Rectangle().fill(Ink.line).frame(height: 1)
        case .table(let rows): TableBlock(rows: rows.map { $0.map(inline) })
        }
    }

    private func inline(_ text: String) -> AttributedString {
        var out = (try? AttributedString(markdown: text, options: .init(interpretedSyntax: .inlineOnlyPreservingWhitespace))) ?? AttributedString(text)
        for run in out.runs {
            if run.inlinePresentationIntent?.contains(.code) == true { out[run.range].font = Fonts.mono }
            else if run.inlinePresentationIntent?.contains(.stronglyEmphasized) == true { out[run.range].font = Fonts.strong }
            if let link = run.link {
                // Links into the skill folder lead nowhere here; only web addresses stay links.
                if ["http", "https"].contains(link.scheme ?? "") { out[run.range].underlineStyle = .single } else { out[run.range].link = nil }
            }
        }
        return out
    }

    enum Block {
        case heading(Int, String), paragraph(String), item(Int, String, String), code(String), quote(String), rule, table([[String]])

        static func parse(_ source: String) -> [Block] {
            var blocks: [Block] = [], text: [String] = [], fence: [String]?, comment = false
            func flush() { if !text.isEmpty { blocks.append(.paragraph(text.joined(separator: " "))); text = [] } }
            var lines = source.replacingOccurrences(of: "\r", with: "").components(separatedBy: "\n")
            if lines.first == "---", let end = lines.dropFirst().firstIndex(of: "---") {      // front matter
                blocks.append(.code(lines[1..<end].joined(separator: "\n")))
                lines.removeSubrange(0...end)
            }
            for line in lines {
                let t = line.trimmingCharacters(in: .whitespaces)
                if let open = fence {
                    if t.hasPrefix("```") { blocks.append(.code(open.joined(separator: "\n"))); fence = nil } else { fence = open + [line] }
                    continue
                }
                if comment || t.hasPrefix("<!--") { comment = !t.contains("-->"); continue }
                if t.hasPrefix("```") { flush(); fence = []; continue }
                if t.isEmpty { flush(); continue }
                if let m = t.firstMatch(of: /^(#{1,6})\s+(.*)$/) { flush(); blocks.append(.heading(m.1.count, String(m.2))); continue }
                if t.wholeMatch(of: /(-{3,}|\*{3,}|_{3,})/) != nil { flush(); blocks.append(.rule); continue }
                if t.hasPrefix("|") {
                    flush()
                    let row = cells(t)
                    if row.allSatisfy({ $0.wholeMatch(of: /:?-+:?/) != nil }) { continue }
                    if case .table(let rows)? = blocks.last { blocks[blocks.count - 1] = .table(rows + [row]) } else { blocks.append(.table([row])) }
                    continue
                }
                if t.hasPrefix(">") {
                    flush()
                    let part = t.dropFirst().trimmingCharacters(in: .whitespaces)
                    if case .quote(let before)? = blocks.last { blocks[blocks.count - 1] = .quote("\(before) \(part)") } else { blocks.append(.quote(part)) }
                    continue
                }
                if let m = line.firstMatch(of: /^(\s*)([-*+]|\d+[.)])\s+(\[[ xX]\]\s+)?(.*)$/) {
                    flush()
                    let box = m.3.map { $0.lowercased().contains("x") ? "[x]" : "[ ]" }
                    blocks.append(.item(m.1.count / 2, box ?? (m.2.count == 1 ? "•" : String(m.2)), String(m.4)))
                    continue
                }
                // An indented line goes on with the list item above.
                if line.hasPrefix("  "), text.isEmpty, case .item(let d, let m, let before)? = blocks.last {
                    blocks[blocks.count - 1] = .item(d, m, "\(before) \(t)")
                    continue
                }
                text.append(t)
            }
            if let open = fence { blocks.append(.code(open.joined(separator: "\n"))) }
            flush()
            return blocks
        }

        private static func cells(_ line: String) -> [String] {
            var body = line.dropFirst()
            if body.hasSuffix("|") { body = body.dropLast() }
            return body.replacingOccurrences(of: "\\|", with: "\u{1}").components(separatedBy: "|")
                .map { $0.trimmingCharacters(in: .whitespaces).replacingOccurrences(of: "\u{1}", with: "|") }
        }
    }
}

/// First row is the header; columns share the width, long cells wrap.
struct TableBlock: View {
    let rows: [[AttributedString]]
    var body: some View {
        Grid(alignment: .topLeading, horizontalSpacing: Space.lg, verticalSpacing: Space.sm) {
            ForEach(Array(rows.enumerated()), id: \.offset) { index, row in
                if index > 0 { Rectangle().fill(Ink.line).frame(height: 1).gridCellUnsizedAxes(.horizontal) }
                GridRow {
                    ForEach(Array(row.enumerated()), id: \.offset) { _, cell in
                        Text(cell).font(index == 0 ? Fonts.smallStrong : Fonts.small).foregroundStyle(index == 0 ? Ink.muted : Ink.text)
                            .fixedSize(horizontal: false, vertical: true).frame(maxWidth: .infinity, alignment: .leading)
                    }
                }
            }
        }
        .framed(Space.md)
    }
}
