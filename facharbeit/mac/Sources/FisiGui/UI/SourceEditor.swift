import AppKit
import FisiGuiKit
import SwiftUI

/// Plain text editor with line numbers and marks of the findings. AppKit, because SwiftUI's TextEditor has no gutter.
struct SourceEditor: NSViewRepresentable {
    @Binding var text: String
    var marks: [Draft.Mark]
    @Binding var jump: Int?
    var label: String

    func makeCoordinator() -> Coordinator { Coordinator(self) }

    func makeNSView(context: Context) -> NSScrollView {
        let view = NSTextView(usingTextLayoutManager: false)
        view.delegate = context.coordinator
        view.isRichText = false
        view.allowsUndo = true
        view.usesFindBar = true
        view.isIncrementalSearchingEnabled = true
        view.isContinuousSpellCheckingEnabled = true
        view.isAutomaticQuoteSubstitutionEnabled = false       // Markdown and front matter need the typed characters
        view.isAutomaticDashSubstitutionEnabled = false
        view.isAutomaticTextReplacementEnabled = false
        let font = Fonts.code(13)
        let style = NSMutableParagraphStyle()
        style.lineHeightMultiple = 1.3
        view.font = font
        view.defaultParagraphStyle = style
        view.textColor = NSColor(Ink.text)
        view.typingAttributes = [.font: font, .foregroundColor: NSColor(Ink.text), .paragraphStyle: style]
        view.backgroundColor = NSColor(Ink.paper)
        view.insertionPointColor = NSColor(Ink.accent)
        view.selectedTextAttributes = [.backgroundColor: NSColor(Ink.accent).withAlphaComponent(0.28)]
        view.textContainerInset = NSSize(width: Space.sm, height: Space.md)
        view.isVerticallyResizable = true
        view.autoresizingMask = .width
        view.maxSize = NSSize(width: CGFloat.greatestFiniteMagnitude, height: .greatestFiniteMagnitude)
        view.textContainer?.widthTracksTextView = true
        view.setAccessibilityLabel(label)
        view.string = text

        let scroll = NSScrollView()
        scroll.hasVerticalScroller = true
        scroll.drawsBackground = true
        scroll.backgroundColor = NSColor(Ink.paper)
        scroll.documentView = view
        let ruler = LineRuler(view)
        scroll.verticalRulerView = ruler
        scroll.hasVerticalRuler = true
        scroll.rulersVisible = true
        scroll.contentView.postsBoundsChangedNotifications = true
        NotificationCenter.default.addObserver(ruler, selector: #selector(LineRuler.redraw), name: NSView.boundsDidChangeNotification, object: scroll.contentView)
        return scroll
    }

    func updateNSView(_ scroll: NSScrollView, context: Context) {
        context.coordinator.parent = self
        guard let view = scroll.documentView as? NSTextView, let ruler = scroll.verticalRulerView as? LineRuler else { return }
        if view.string != text { view.string = text; view.undoManager?.removeAllActions() }
        ruler.marks = marks
        if let line = jump {
            DispatchQueue.main.async {
                jump = nil
                let range = Self.range(of: line, in: view.string as NSString)
                view.setSelectedRange(range)
                view.scrollRangeToVisible(range)
                view.window?.makeFirstResponder(view)
            }
        }
    }

    static func range(of line: Int, in text: NSString) -> NSRange {
        var start = 0
        for _ in 1..<max(1, line) where start < text.length { start = NSMaxRange(text.lineRange(for: NSRange(location: start, length: 0))) }
        return text.lineRange(for: NSRange(location: min(start, text.length), length: 0))
    }

    final class Coordinator: NSObject, NSTextViewDelegate {
        var parent: SourceEditor
        init(_ parent: SourceEditor) { self.parent = parent }
        func textDidChange(_ notification: Notification) {
            guard let view = notification.object as? NSTextView else { return }
            parent.text = view.string
            view.enclosingScrollView?.verticalRulerView?.needsDisplay = true
        }
    }
}

final class LineRuler: NSRulerView {
    private weak var textView: NSTextView?
    private var byLine: [Int: Draft.Mark] = [:]
    var marks: [Draft.Mark] = [] {
        didSet {
            guard marks != oldValue else { return }
            byLine = Dictionary(marks.compactMap { m in m.zeile.map { ($0, m) } }) { first, _ in first }     // heaviest first
            needsDisplay = true
        }
    }

    init(_ textView: NSTextView) {
        self.textView = textView
        super.init(scrollView: nil, orientation: .verticalRuler)
        clientView = textView
        ruleThickness = 56
        clipsToBounds = true
    }
    @available(*, unavailable) required init(coder: NSCoder) { fatalError() }

    @objc func redraw() { needsDisplay = true }

    override func draw(_ dirtyRect: NSRect) {
        NSColor(Ink.panel).setFill()
        bounds.fill()
        guard let view = textView, let layout = view.layoutManager, let container = view.textContainer else { return }
        let text = view.string as NSString
        let visible = layout.characterRange(forGlyphRange: layout.glyphRange(forBoundingRect: view.visibleRect, in: container), actualGlyphRange: nil)
        var line = 1, index = 0
        while index < visible.location { index = NSMaxRange(text.lineRange(for: NSRange(location: index, length: 0))); if index <= visible.location { line += 1 } }
        index = text.lineRange(for: NSRange(location: min(visible.location, text.length), length: 0)).location
        let offset = convert(NSPoint.zero, from: view).y + view.textContainerInset.height
        let attributes: [NSAttributedString.Key: Any] = [.font: Fonts.code(11), .foregroundColor: NSColor(Ink.muted)]
        while index <= NSMaxRange(visible) {
            let rect = index < text.length ? layout.lineFragmentRect(forGlyphAt: layout.glyphIndexForCharacter(at: index), effectiveRange: nil) : layout.extraLineFragmentRect
            if rect.height > 0 {
                let label = NSAttributedString(string: "\(line)", attributes: attributes)
                label.draw(at: NSPoint(x: ruleThickness - Space.sm - label.size().width, y: offset + rect.midY - label.size().height / 2))
                if let mark = byLine[line] {
                    let config = NSImage.SymbolConfiguration(pointSize: 11, weight: .medium).applying(.init(paletteColors: [NSColor(mark.gewicht.color)]))
                    NSImage(systemSymbolName: mark.gewicht.symbol, accessibilityDescription: mark.art)?.withSymbolConfiguration(config)?
                        .draw(in: NSRect(x: Space.xs, y: offset + rect.midY - 7, width: 14, height: 14), from: .zero, operation: .sourceOver, fraction: 1, respectFlipped: true, hints: nil)
                }
            }
            guard index < text.length else { break }
            index = NSMaxRange(text.lineRange(for: NSRange(location: index, length: 0)))
            line += 1
        }
    }
}
