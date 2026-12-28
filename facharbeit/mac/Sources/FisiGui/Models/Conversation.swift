import FisiGuiKit
import Foundation
import Observation

/// One conversation with Claude. Only one run is active in the whole app.
@Observable final class Conversation {
    struct Turn: Identifiable {
        enum Kind { case user(String), answer(speaker: String, text: String), steps([String]), error(String), note(String), notice(String), deniedExport(DeniedExport) }
        let id = UUID()
        var kind: Kind
        var block: String?
    }

    let mode: String
    private unowned let app: AppModel
    var request = ""
    /// The answer being written and what became of the last one.
    var draft = ReplyDraft()
    var reply: String { get { draft.text } set { draft.text = newValue } }
    private var asked = ""
    var model = ""
    var permission = "read"
    var folien = ""
    var ausschuss = "keine"
    var rolle = "gemischt"
    private(set) var turns: [Turn] = []
    private(set) var running = false
    private(set) var session: String?
    private(set) var clock: String?
    private(set) var historyId: String?
    private var job: String?
    private var cancelled = false
    private var ticking: Task<Void, Never>?

    init(_ mode: String, app: AppModel) { (self.mode, self.app) = (mode, app) }

    /// An entry of the history, to read and to go on with.
    init(entry: HistoryEntry, canResume: Bool, app: AppModel) {
        (mode, self.app) = (entry.key, app)
        permission = entry.permission ?? "read"
        session = canResume ? entry.session_id : nil
        historyId = entry.id
        add(entry.events ?? [])
    }

    /// The chamber comes from the project file at this moment, for every run alike.
    private func payload() async -> [String: JSON] {
        var p: [String: JSON] = ["mode": .string(mode), "file": .string(app.file), "request": .string(request), "model": .string(model)]
        p["kammer"] = .string(await app.profile().kammer)
        if !app.info.claude_unsafe { p["permission"] = .string(permission) }
        if mode == "praesentation" { p["folien"] = .string(folien) }
        if mode == "fachgespraech" { p["ausschuss"] = .string(ausschuss); p["rolle"] = .string(rolle) }
        return p
    }

    private func plan(_ payload: [String: JSON]) async throws -> RunStart {
        let prompts: JSON = try await app.api.get("/api/prompts")
        return try app.core.run("startRun", ["prompts": prompts, "request": .object(payload), "unrestricted": .bool(app.info.claude_unsafe)] as JSON)
    }

    func prompt() async -> String? {
        do { return try await plan(await payload()).prompt } catch { app.say(error.localizedDescription); return nil }
    }

    func start() async {
        guard app.activeTalk == nil else { app.say("Es läuft schon eine Anfrage an Claude."); return }
        app.activeTalk = self
        let file = app.file
        let echo = [file.isEmpty ? "" : "Datei: \(file)", request.trimmingCharacters(in: .whitespacesAndNewlines)].filter { !$0.isEmpty }.joined(separator: "\n")
        do {
            guard await app.flush() else { throw CoreError("Ein Text ist noch nicht gespeichert.") }
            var body = await payload()
            let plan = try await plan(body)
            body["prompt"] = .string(plan.prompt)
            if let system = plan.system { body["system"] = .string(system) }
            let id = try await send(body)
            asked = request
            (turns, session, historyId, request) = ([], nil, nil, "")
            draft.begin()
            if mode == "fachgespraech" { setClock("reset") }
            add([RunEvent(kind: "user", text: echo.isEmpty ? "(ohne Anliegen gestartet)" : echo)])
            follow(id, review: plan.befunde ? file : nil)
        } catch { fail(error) }
    }

    /// `instead`: sends these words; a draft stays in the field.
    func answer(instead: String? = nil) async {
        guard let session, instead != nil || draft.canSend else { return }
        guard app.activeTalk == nil else { app.say("Es läuft schon eine Anfrage an Claude."); return }
        // Taken before the first pause, so a second click finds nothing to send.
        guard let text = draft.take(closes: mode == "fachgespraech" && ReplyDraft.endsRound(instead ?? reply), instead: instead) else { return }
        app.activeTalk = self
        do {
            guard await app.flush() else { throw CoreError("Ein Text ist noch nicht gespeichert.") }
            var body = await payload()
            body["request"] = .string(text)
            body["session_id"] = .string(session)
            body["history_id"] = historyId.map(JSON.string) ?? .null
            body["followup"] = true
            let id = try await send(body)
            asked = ""
            add([RunEvent(kind: "user", text: text)])
            follow(id, review: nil)
        } catch { fail(error) }
    }

    /// Ends the questions of an oral exam and asks for the evaluation. A draft stays in the field.
    func evaluate() async { await answer(instead: "Auswertung") }

    /// Back to the start: the old round stays in the history.
    func restart() {
        guard !running else { return }
        (turns, session, historyId, draft) = ([], nil, nil, ReplyDraft())
        if mode == "fachgespraech" { setClock("reset") }
    }

    /// The state of the round in words, for the eye and for VoiceOver alike.
    var status: String {
        switch draft.phase {
        case .running: "Claude arbeitet … Du kannst schon weiterschreiben, senden geht danach."
        case .failed: reply.isEmpty ? "Der letzte Lauf ist gescheitert oder wurde abgebrochen." : "Der letzte Lauf ist gescheitert oder wurde abgebrochen. Dein Text steht noch im Feld."
        case .closed: "Diese Runde ist abgeschlossen. Du kannst nachfragen oder eine neue Runde beginnen."
        case .open: reply.isEmpty ? "Claude wartet auf Deine Antwort." : "Entwurf, noch nicht gesendet."
        }
    }

    func cancel() async {
        guard let job, !cancelled else { return }
        cancelled = true
        do { let _: JSON = try await app.api.post("/api/job/\(job)/cancel", [:] as JSON) }
        catch { cancelled = false; turns.append(Turn(kind: .error(error.localizedDescription))) }
    }

    private func send(_ body: [String: JSON]) async throws -> String {
        guard let id = (try await app.api.post("/api/claude", JSON.object(body)) as JSON)["job"].string else { throw CoreError("Der Lauf ließ sich nicht starten.") }
        return id
    }

    private func fail(_ error: Error) {
        app.activeTalk = nil
        draft.finish(failed: true)
        turns.append(Turn(kind: .error(error.localizedDescription)))
    }

    private func follow(_ id: String, review file: String?) {
        (job, cancelled, running) = (id, false, true)
        if mode == "fachgespraech" { setClock("pause") }
        let epoch = app.epoch, api = app.api!
        Task {
            var since = 0, answer = "", failed = false
            do {
                while true {
                    let snap = try await poll(id, since: since, api: api)
                    since = snap.next
                    session = snap.session_id ?? session
                    historyId = snap.history_id ?? historyId
                    let events = snap.events.filter { $0.kind != "session" }
                    for event in events {
                        if event.kind == "text" || (event.kind == "result" && !(event.text ?? "").isEmpty) { answer = event.text ?? "" }
                        if event.is_error == true { failed = true }
                    }
                    add(events)
                    if snap.done {
                        let code = snap.exit_code ?? 0
                        if code != 0 { failed = true; turns.append(Turn(kind: .note("Claude Code beendet mit Exit-Code \(code)."))) }
                        if let file, code == 0, !failed, !cancelled, epoch == app.epoch {
                            let review: Review = try app.core.run("recordReview", ["progress": app.progress, "antwort": .string(answer), "file": .string(file), "mode": .string(mode)] as JSON)
                            if review.geaendert { await app.keep(review.progress) }
                            turns.append(Turn(kind: .notice(review.meldung)))
                        }
                        break
                    }
                    try await Task.sleep(for: .milliseconds(700))
                }
            } catch { failed = true; turns.append(Turn(kind: .error(error.localizedDescription))) }
            draft.finish(failed: failed || cancelled)
            if failed || cancelled, request.isEmpty { request = asked }
            asked = ""
            (job, running) = (nil, false)
            app.announce(failed || cancelled ? status : "Claude hat geantwortet.")
            if let last = turns.last(where: { if case .answer = $0.kind { true } else { false } }) { app.scrollTarget = "turn-\(last.id)" }
            app.activeTalk = nil
            if mode == "fachgespraech" { setClock("question") }
            guard epoch == app.epoch, app.boot == .ready else { return }
            await app.reloadHistoryCount()
            await app.reloadFilesOrSay()          // with "Dateien ändern" there may be new files
        }
    }

    /// The run goes on in the server while single requests fail, e.g. after sleep. Ends when the server is gone or does not know the job.
    private func poll(_ id: String, since: Int, api: API) async throws -> RunSnapshot {
        var tries = 0
        while true {
            do { return try await api.get("/api/job/\(id)", ["since": String(since)]) }
            catch let error as APIError where !(400..<500).contains(error.status ?? 0) && tries < 30 && app.boot == .ready && app.api === api {
                tries += 1
                try await Task.sleep(for: .seconds(1))
            } catch {
                // Not followed any longer, so it must not go on unseen.
                let _: JSON? = try? await api.post("/api/job/\(id)/cancel", [:] as JSON)
                throw error
            }
        }
    }

    private func add(_ events: [RunEvent]) {
        for event in events {
            let text = event.text ?? ""
            switch event.kind {
            case "user": if !text.isEmpty { turns.append(Turn(kind: .user(text))) }
            case "text":
                let speaker: String = event.model == nil && event.host == nil ? "Claude"
                    : (try? app.core.run("sourceLabel", ["model": event.model.map(JSON.string) ?? .null, "host": event.host.map(JSON.string) ?? .null] as JSON)) ?? "Claude"
                let shown: String = (try? app.core.run("prose", ["text": .string(text), "partial": .bool(event.partial ?? false)] as JSON)) ?? text
                let kind = Turn.Kind.answer(speaker: speaker, text: shown)
                // A streamed answer arrives as growing snapshots of the same block.
                if let block = event.block, let i = turns.lastIndex(where: { $0.block == block }) { turns[i].kind = kind }
                else { turns.append(Turn(kind: kind, block: event.block)) }
            case "tool":
                if let last = turns.indices.last, case .steps(let list) = turns[last].kind { turns[last].kind = .steps(list + [text]) }
                else { turns.append(Turn(kind: .steps([text]))) }
            case "result":
                if event.is_error == true { turns.append(Turn(kind: .error(text.isEmpty ? "Claude meldet einen Fehler." : text))) }
                var bits: [String] = []
                if let ms = event.duration_ms { bits.append("\(Int((ms / 1000).rounded())) s") }
                if let cost = event.cost_usd { bits.append(String(format: "%.3f USD", locale: Locale(identifier: "de_DE"), cost)) }
                if let denied = event.denials, !denied.isEmpty { bits.append("nicht erlaubt: \(Set(denied).sorted().joined(separator: ", "))") }
                if !bits.isEmpty { turns.append(Turn(kind: .note(bits.joined(separator: " · ")))) }
                if let export = event.denied_export { turns.append(Turn(kind: .deniedExport(export))) }
            case "error": turns.append(Turn(kind: .error(text.isEmpty ? "Fehler" : text)))
            case "log": if !text.isEmpty { turns.append(Turn(kind: .note(text))) }
            default: break
            }
        }
    }

    // MARK: Clock of the oral exam

    private func setClock(_ what: String) {
        let text: String = (try? app.core.run("clock", JSON.string(what))) ?? ""
        if clock != nil { clock = text }
    }

    func toggleClock() {
        ticking?.cancel()
        if clock != nil { clock = nil; return }
        clock = ""
        setClock("read")
        ticking = Task { [weak self] in
            while !Task.isCancelled {
                try? await Task.sleep(for: .seconds(1))
                guard let self, !Task.isCancelled else { return }
                setClock("read")
            }
        }
    }
}
