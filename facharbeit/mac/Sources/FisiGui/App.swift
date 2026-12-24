import FisiGuiKit
import SwiftUI

@main struct FisiGuiApp: App {
    @NSApplicationDelegateAdaptor private var delegate: AppDelegate
    @State private var app = AppModel()
    @Environment(\.openWindow) private var openWindow

    init() { Fonts.register() }

    var body: some Scene {
        Window("FISI-GUI", id: "main") {
            RootView()
                .environment(app)
                .preferredColorScheme(.dark)
                .font(Fonts.body)
                .foregroundStyle(Ink.text)
                .tint(Ink.accent)
                .frame(minWidth: 960, minHeight: 600)
                .noInitialFocus()
                .task {
                    // Runs again when the window comes back after "Zurück zum Text"; the app is started once.
                    guard delegate.app == nil else { return }
                    delegate.reopen = { openWindow(id: "main") }
                    delegate.app = app
                    await app.start()
                    AgentRun.startIfRequested(app)
                }
        }
        .defaultSize(width: 1280, height: 820)
        .windowToolbarStyle(.unified)
        .commands { Commands(app: app) }
    }
}

final class AppDelegate: NSObject, NSApplicationDelegate {
    var app: AppModel?
    var reopen: () -> Void = {}
    private var closing = false

    func applicationDidFinishLaunching(_ notification: Notification) { NSApp.appearance = NSAppearance(named: .darkAqua) }
    func applicationShouldTerminateAfterLastWindowClosed(_ sender: NSApplication) -> Bool { true }

    /// Unsaved text is written first. If that fails, the person decides.
    func applicationShouldTerminate(_ sender: NSApplication) -> NSApplication.TerminateReply {
        guard let app else { return .terminateNow }
        guard !closing else { return .terminateLater }
        closing = true
        Task {
            var leave = await app.flush()
            if !leave {
                let alert = NSAlert()
                alert.messageText = "Ein Text ist noch nicht gespeichert"
                alert.informativeText = "Beim Beenden geht er verloren."
                alert.addButton(withTitle: "Zurück zum Text")
                alert.addButton(withTitle: "Trotzdem beenden")
                leave = alert.runModal() == .alertSecondButtonReturn
            }
            if leave { app.server.stopNow() }
            closing = leave
            sender.reply(toApplicationShouldTerminate: leave)
            if !leave { reopen() }          // the red button has closed the window already
        }
        return .terminateLater
    }

    func applicationWillTerminate(_ notification: Notification) {
        app?.server.stopNow()
        if AgentRun.exitCode != 0 { exit(AgentRun.exitCode) }
    }
}

/// Every action of the window also has a menu item.
struct Commands: SwiftUI.Commands {
    let app: AppModel
    private var ready: Bool { app.boot == .ready }
    private func go(_ page: Page) { Task { await app.go(page) } }

    var body: some SwiftUI.Commands {
        CommandGroup(replacing: .appSettings) {
            Button("Einrichtung …") { go(.setup) }.keyboardShortcut(",").disabled(!ready)
        }
        CommandGroup(replacing: .newItem) {
            Button("Projektordner wählen …") { app.pickProject() }.keyboardShortcut("o").disabled(!ready)
            Button("Projektordner im Finder zeigen") { NSWorkspace.shared.open(URL(fileURLWithPath: app.info.project_dir)) }.disabled(!ready)
            Button("Dateien neu einlesen") { Task { await app.reloadFilesOrSay() } }.keyboardShortcut("r").disabled(!ready)
        }
        SidebarCommands()
        CommandGroup(after: .sidebar) {
            Button(app.showsInspector ? "Dateivorschau ausblenden" : "Dateivorschau einblenden") { app.showsInspector.toggle() }
                .keyboardShortcut("i", modifiers: [.command, .option]).disabled(!ready)
        }
        ToolbarCommands()
        CommandMenu("Gehe zu") {
            Button("Fahrplan") { go(.plan) }.keyboardShortcut("0")
            Divider()
            if ready {
                ForEach(Array(app.info.phases.enumerated()), id: \.element.id) { i, phase in
                    Button(phase.label) { go(.phase(phase.key)) }.keyboardShortcut(KeyEquivalent(Character("\(i + 1)")))
                }
                Divider()
                ForEach(Page.material, id: \.self) { page in Button(page.title) { go(page) } }
            }
        }
    }
}
