import FisiGuiKit
import SwiftUI

struct WriteView: View {
    @Environment(AppModel.self) private var app
    @State private var naming = false
    @State private var name = "entwurf.md"

    var body: some View {
        @Bindable var editor = app.editor!
        ListDetail(selection: Binding<String?>(get: { editor.path.isEmpty ? nil : editor.path }, set: { p in if let p { Task { await editor.open(p) } } })) {
            ForEach(editor.files, id: \.self) { f in
                ListRow(title: f, sub: (try? app.core.run("kindLabel", ["path": .string(f), "rollen": app.progress["rollen"]] as JSON)) ?? "", symbol: "doc.text").tag(f)
            }
            Button("Neue Datei …", systemImage: "plus") { naming = true }.buttonStyle(.plain).foregroundStyle(Ink.text).padding(.vertical, Space.xs)
        } content: {
            if editor.files.isEmpty {
                Detail { PageHead(title: "Schreiben"); Notice(text: "Noch keine Markdown- oder Textdatei.", sub: "Leg unter „Vorlagen“ eine Kopie an oder beginne mit „Neue Datei“.") }
            } else if !editor.path.isEmpty { text(editor) }
            else if let error = editor.error { Detail { Notice(text: error, isError: true) } }
        }
        .task(id: app.epoch) { if editor.path.isEmpty, let first = editor.files.first(where: { $0 == app.file }) ?? editor.files.first { await editor.open(first) } }
        .alert("Neue Datei", isPresented: $naming) {
            TextField("Name", text: $name)
            Button("Anlegen") { let file = name.trimmingCharacters(in: .whitespaces); if !file.isEmpty { Task { _ = await editor.create(file) } } }
            Button("Abbrechen", role: .cancel) {}
        } message: { Text("Name der neuen Datei im Projektordner.") }
    }

    private func text(_ model: EditorModel) -> some View {
        @Bindable var editor = model
        return VStack(alignment: .leading, spacing: 0) {
            HStack(spacing: Space.md) {
                Text(editor.path).font(Fonts.section).lineLimit(1).truncationMode(.middle).accessibilityAddTraits(.isHeader)
                if let saver = editor.saver { SaveState(saver: saver) }
                Spacer()
                Text("Prüfen").hint()
                Picker("Prüfen", selection: $editor.action) { Text("nicht prüfen").tag(""); Text("als Projektantrag").tag("check_antrag"); Text("als Dokumentation").tag("check_doc") }.labelsHidden().fixedSize()
            }
            .padding(.horizontal, Space.lg).padding(.vertical, Space.md)
            if let error = editor.error { Notice(text: error, isError: true).padding(.horizontal, Space.lg).padding(.bottom, Space.md) }
            if let saver = editor.saver, saver.conflict != nil || saver.failure != nil { ConflictNotice(saver: saver) { Task { await editor.reload() } }.padding(.horizontal, Space.lg).padding(.bottom, Space.md) }
            Rectangle().fill(Ink.line).frame(height: 1)
            SourceEditor(text: $editor.text, marks: editor.draft?.marken ?? [], jump: $editor.jump, label: "Text von \(editor.path)").id(editor.path)
            Rectangle().fill(Ink.line).frame(height: 1)
            findings(editor)
        }
        .background(Ink.paper)
    }

    private func findings(_ editor: EditorModel) -> some View {
        let marks = editor.draft?.marken ?? []
        return VStack(alignment: .leading, spacing: 0) {
            Text(editor.action.isEmpty ? "Wähle oben eine Prüfung, dann stehen die Befunde an der Zeile." : editor.checking && editor.draft == nil ? "Wird geprüft …" : editor.draft?.status ?? "")
                .hint().padding(.horizontal, Space.lg).padding(.vertical, Space.sm)
            if !marks.isEmpty {
                ScrollView {
                    LazyVStack(alignment: .leading, spacing: 0) {
                        ForEach(Array(marks.enumerated()), id: \.offset) { _, m in
                            Button { if let line = m.zeile { editor.jump = line } } label: {
                                HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
                                    Image(systemName: m.gewicht.symbol).foregroundStyle(m.gewicht.color).accessibilityLabel(m.art)
                                    Text(m.zeile.map { "Zeile \($0)" } ?? "Ganze Datei").font(Fonts.small).foregroundStyle(Ink.muted).frame(width: 72, alignment: .leading)
                                    Text(m.text).multilineTextAlignment(.leading)
                                    Spacer(minLength: 0)
                                }
                                .padding(.horizontal, Space.lg).padding(.vertical, Space.sm).contentShape(.rect)
                            }
                            .buttonStyle(.plain)
                        }
                    }
                }
                .frame(height: 160)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Ink.panel)
    }
}
