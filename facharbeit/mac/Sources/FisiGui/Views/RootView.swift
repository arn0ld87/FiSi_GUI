import FisiGuiKit
import SwiftUI

struct RootView: View {
    @Environment(AppModel.self) private var app

    var body: some View {
        switch app.boot {
        case .starting:
            VStack(spacing: Space.md) {
                ProgressView().controlSize(.small)
                Text("FISI-GUI startet …").foregroundStyle(Ink.muted)
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity).background(Ink.paper)
        case .failed(let reason):
            VStack(alignment: .leading, spacing: Space.lg) {
                PageHead(title: "Das Programm kann gerade nicht arbeiten")
                Notice(text: reason, isError: true)
                HStack {
                    Button("Erneut versuchen") { Task { await app.start() } }.buttonStyle(.primary)
                    if reason.contains("Python") {
                        Link("python.org öffnen", destination: URL(string: "https://www.python.org/downloads/macos/")!).buttonStyle(.secondary)
                        Link("Web-Version öffnen", destination: URL(string: "https://fisi.alex-schneider.dev")!).buttonStyle(.secondary)
                    }
                }
            }
            .frame(maxWidth: 560).padding(Space.section)
            .frame(maxWidth: .infinity, maxHeight: .infinity).background(Ink.paper)
        case .ready: MainView()
        }
    }
}

private struct MainView: View {
    @Environment(AppModel.self) private var app

    var body: some View {
        @Bindable var app = app
        NavigationSplitView {
            Sidebar().navigationSplitViewColumnWidth(min: 200, ideal: 220, max: 280)
        } detail: {
            content
                .frame(maxWidth: .infinity, maxHeight: .infinity)
                .background(Ink.paper)
                .overlay(alignment: .bottom) { ToastView() }
                .navigationTitle(app.title)
                .toolbar { items }
        }
        .inspector(isPresented: $app.showsInspector) {
            PreviewInspector().inspectorColumnWidth(min: 280, ideal: 380, max: 640)
        }
    }

    @ViewBuilder private var content: some View {
        switch app.page {
        case .plan: PlanView()
        case .phase(let key): PhaseView(key: key).id(key)
        case .antrag: AntragView()
        case .write: WriteView()
        case .calc: CalcView()
        case .templates: TemplatesView()
        case .library: LibraryView()
        case .history: HistoryView()
        case .setup: SetupView()
        }
    }

    @ToolbarContentBuilder private var items: some ToolbarContent {
        ToolbarItemGroup {
            Picker("Datei", selection: Binding(get: { app.file }, set: { app.pick($0) })) {
                Text(app.files.isEmpty ? "Keine Dokumente im Projektordner" : "Datei wählen …").tag("")
                ForEach(app.files, id: \.self) { Text($0).tag($0) }
            }
            .frame(maxWidth: 280)
            .help("Mit dieser Datei arbeiten Prüfungen und Claude")
            Button("Dateien neu einlesen", systemImage: "arrow.clockwise") { Task { await app.reloadFilesOrSay() } }.help("Dateien neu einlesen (⌘R)")
        }
        ToolbarSpacer(.fixed)
        ToolbarItem {
            Button("Dateivorschau", systemImage: "sidebar.trailing") { app.showsInspector.toggle() }.help("Dateivorschau ein- oder ausblenden (⌥⌘I)")
        }
    }
}

private struct ToastView: View {
    @Environment(AppModel.self) private var app
    @Environment(\.accessibilityReduceMotion) private var calm
    var body: some View {
        ZStack {
            if let text = app.toast {
                Text(text).padding(.horizontal, Space.lg).padding(.vertical, Space.md)
                    .background(Ink.raised).overlay { Rectangle().strokeBorder(Ink.edge) }
                    .padding(Space.xxl).transition(.opacity)
            }
        }
        .animation(calm ? nil : .easeOut(duration: 0.16), value: app.toast)
        .accessibilityHidden(true)      // announced by AppModel.say
    }
}

private struct Sidebar: View {
    @Environment(AppModel.self) private var app

    var body: some View {
        List(selection: Binding<Page?>(get: { app.page }, set: { new in if let new { Task { await app.go(new) } } })) {
            row(.plan)
            Section("Phasen") {
                ForEach(Array(app.info.phases.enumerated()), id: \.element.id) { i, phase in
                    let state = app.overview?.etappen.first { $0.key == phase.key }
                    Label(phase.label, systemImage: state?.erledigt == true ? (state?.uebersprungen == true ? "minus.circle" : "checkmark.circle") : "\(i + 1).circle")
                        .tag(Page.phase(phase.key))
                        .accessibilityValue(state?.uebersprungen == true ? "übersprungen" : state?.erledigt == true ? "erledigt" : "")
                }
            }
            Section("Material") { ForEach(Page.material, id: \.self, content: row) }
        }
        .safeAreaInset(edge: .bottom, spacing: 0) {
            VStack(spacing: 0) {
                // What every check and run is based on stands where it is always seen.
                Button { app.intake = "kammerprofil"; Task { await app.go(.plan) } } label: {
                    HStack(spacing: Space.sm) {
                        Image(systemName: "building.columns").foregroundStyle(.secondary)
                        VStack(alignment: .leading, spacing: 0) {
                            Text(chamber).lineLimit(1).truncationMode(.tail)
                            Text("Kammer").font(.caption).foregroundStyle(.secondary)
                        }
                        Spacer(minLength: 0)
                    }
                    .padding(Space.sm)
                    .contentShape(.rect)
                }
                .buttonStyle(.plain)
                .help("Kammer: \(chamber). Ändern unter Deinen Angaben.")
                .accessibilityLabel("Kammer: \(chamber). Ändern")
                Button { Task { await app.go(.setup) } } label: {
                    HStack(spacing: Space.sm) {
                        Image(systemName: "folder").foregroundStyle(.secondary)
                        VStack(alignment: .leading, spacing: 0) {
                            Text(URL(fileURLWithPath: app.info.project_dir).lastPathComponent).lineLimit(1).truncationMode(.middle)
                            Text("Einrichtung").font(.caption).foregroundStyle(.secondary)
                        }
                        Spacer(minLength: 0)
                    }
                    .padding(Space.sm)
                    .background(app.page == .setup ? AnyShapeStyle(.quaternary) : AnyShapeStyle(.clear), in: .rect(cornerRadius: 8))
                    .contentShape(.rect)
                }
                .buttonStyle(.plain)
                .help(app.info.project_dir)
                .accessibilityLabel("Einrichtung, Projektordner \(app.info.project_dir)")
            }
            .padding(Space.sm)
        }
    }

    private var chamber: String { app.overview.flatMap { $0.kammer.name.isEmpty ? nil : $0.kammer.name } ?? "Noch nicht festgelegt" }

    private func row(_ page: Page) -> some View {
        Label(page.title, systemImage: page.symbol).badge(page == .history ? app.historyCount : 0)
            .tag(page)      // last: a badge around it hides the tag, and the row cannot be selected
    }
}

/// Lines of the chosen file with number and mark of the finding.
private struct PreviewInspector: View {
    @Environment(AppModel.self) private var app
    @State private var file: FilePreview?
    @State private var lines: [String] = []
    @State private var error: String?

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            VStack(alignment: .leading, spacing: Space.xs) {
                Text(app.file.isEmpty ? "Dateivorschau" : app.file).font(Fonts.strong).lineLimit(1).truncationMode(.middle)
                if let file, file.path == app.file {
                    let size = file.size < 1024 ? "\(file.size) Byte" : "\((Double(file.size) / 1024).formatted(.number.precision(.fractionLength(0...1)).locale(Locale(identifier: "de_DE")))) KB"
                    Text(file.text == nil ? size : "\(lines.count) Zeilen · \(size)\(file.truncated == true ? " · gekürzt" : "")").hint()
                }
            }
            .padding(Space.md)
            Rectangle().fill(Ink.line).frame(height: 1)
            if app.file.isEmpty {
                empty("Keine Datei gewählt", "Wähle oben in der Leiste eine Datei. Befunde mit Zeilenangabe springen dann hier an ihre Stelle.")
            } else if let error { Notice(text: error, isError: true).padding(Space.md)
            } else if file != nil, file?.text == nil {
                empty("Keine Vorschau für dieses Format", "Die Vorschau zeigt Markdown, Text, CSV und HTML. Die Prüfungen lesen die Datei trotzdem.")
            } else { source }
            Spacer(minLength: 0)
        }
        .background(Ink.panel)
        .task(id: "\(app.file)|\(app.epoch)|\(app.revision)") { await load() }
    }

    private var source: some View {
        let marks = app.markers[app.file] ?? [:], target = app.target?.file == app.file ? app.target?.line : nil
        return ScrollViewReader { proxy in
            ScrollView {
                LazyVStack(alignment: .leading, spacing: 0) {
                    ForEach(lines.indices, id: \.self) { i in
                        let weight = marks[i + 1]
                        HStack(alignment: .firstTextBaseline, spacing: Space.sm) {
                            Image(systemName: weight?.symbol ?? "circle").font(.system(size: 9)).foregroundStyle(weight?.color ?? .clear).accessibilityHidden(weight == nil)
                            Text("\(i + 1)").foregroundStyle(Ink.muted).frame(width: 32, alignment: .trailing)
                            Text(lines[i].isEmpty ? " " : lines[i]).frame(maxWidth: .infinity, alignment: .leading).textSelection(.enabled)
                        }
                        .font(Fonts.mono)
                        .padding(.horizontal, Space.sm).padding(.vertical, 1)
                        .background(i + 1 == target ? Ink.raised : .clear)
                        .overlay(alignment: .leading) { if i + 1 == target { Rectangle().fill(Ink.accent).frame(width: 2) } }
                        .id(i + 1)
                    }
                }
                .padding(.vertical, Space.sm)
            }
            .task(id: "\(target ?? 0)|\(lines.count)") {
                guard let target, target <= lines.count else { return }
                try? await Task.sleep(for: .milliseconds(80))
                proxy.scrollTo(target, anchor: .center)
            }
        }
    }

    private func empty(_ title: String, _ text: String) -> some View {
        VStack(alignment: .leading, spacing: Space.xs) { Text(title).font(Fonts.strong); Text(text).hint() }.padding(Space.md)
    }

    private func load() async {
        guard !app.file.isEmpty else { file = nil; lines = []; return }
        do {
            let new: FilePreview = try await app.api.get("/api/file", ["path": app.file])
            guard !Task.isCancelled else { return }
            (file, error) = (new, nil)
            lines = (new.text ?? "").replacingOccurrences(of: "\r", with: "").components(separatedBy: "\n")
        } catch { if !Task.isCancelled { self.error = error.localizedDescription } }
    }
}
