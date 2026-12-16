// The window first shows the bundled web version (no AI, everything in the browser engine).
// On desktop, if Python 3 and the Claude CLI are installed, the app starts the bundled local
// server (facharbeit/gui, the same code as the local version) and switches the window to it.
// AI then runs through the user's own `claude` login. The page never gets app commands.

#[cfg(desktop)]
mod local {
    use std::io::{BufRead, BufReader};
    use std::path::{Path, PathBuf};
    use std::process::{Child, Command, Stdio};
    use std::sync::Mutex;
    use std::time::Duration;
    use tauri::{AppHandle, Manager, Url};

    pub struct Server(pub Mutex<Option<Child>>);

    /// PATH of the user's login shell: apps started from the Dock or Finder only get a minimal PATH,
    /// but `claude` and Homebrew's python live in paths the shell profile adds.
    fn user_path() -> String {
        let mut parts: Vec<String> = Vec::new();
        #[cfg(unix)]
        {
            let shell = std::env::var("SHELL").unwrap_or_else(|_| "/bin/zsh".into());
            if let Ok(out) = Command::new(&shell)
                .args(["-lc", "printf %s \"$PATH\""])
                .stdin(Stdio::null())
                .stderr(Stdio::null())
                .output()
            {
                if out.status.success() {
                    parts.push(String::from_utf8_lossy(&out.stdout).trim().to_string());
                }
            }
            if let Some(home) = std::env::var_os("HOME") {
                let home = PathBuf::from(home);
                for p in [".local/bin", ".claude/local", ".npm-global/bin"] {
                    parts.push(home.join(p).to_string_lossy().into_owned());
                }
            }
            parts.push("/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin".into());
        }
        if let Ok(p) = std::env::var("PATH") {
            parts.push(p);
        }
        let sep = if cfg!(windows) { ";" } else { ":" };
        parts
            .into_iter()
            .filter(|p| !p.is_empty())
            .collect::<Vec<_>>()
            .join(sep)
    }

    fn find(name: &str, path: &str) -> Option<PathBuf> {
        let sep = if cfg!(windows) { ';' } else { ':' };
        let exts: &[&str] = if cfg!(windows) {
            &[".exe", ".cmd", ".bat"]
        } else {
            &[""]
        };
        for dir in path.split(sep).filter(|d| !d.is_empty()) {
            for ext in exts {
                let cand = Path::new(dir).join(format!("{name}{ext}"));
                if cand.is_file() {
                    return Some(cand);
                }
            }
        }
        None
    }

    /// Python 3.10 or newer, the minimum of the local server.
    fn python(path: &str) -> Option<PathBuf> {
        for name in ["python3", "python"] {
            if let Some(bin) = find(name, path) {
                let ok = Command::new(&bin)
                    .args([
                        "-c",
                        "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)",
                    ])
                    .env("PATH", path)
                    .stdin(Stdio::null())
                    .stdout(Stdio::null())
                    .stderr(Stdio::null())
                    .status()
                    .map(|s| s.success())
                    .unwrap_or(false);
                if ok {
                    return Some(bin);
                }
            }
        }
        None
    }

    /// Default project folder for the local version: Documents/FISI-Projekt.
    fn project_dir(app: &AppHandle) -> Option<PathBuf> {
        let dir = app.path().document_dir().ok()?.join("FISI-Projekt");
        std::fs::create_dir_all(&dir).ok()?;
        Some(dir)
    }

    pub fn start(app: AppHandle) {
        if std::env::var("FISI_DESKTOP_WEB_ONLY").as_deref() == Ok("1") {
            return;
        }
        let path = user_path();
        // Without the Claude CLI there is no AI; the bundled web version stays.
        if find("claude", &path).is_none() {
            return;
        }
        let Some(py) = python(&path) else { return };
        let Ok(res) = app.path().resource_dir() else {
            return;
        };
        let script = res.join("fisi").join("gui").join("fisi-gui.py");
        let skill = res.join("fisi").join("abschlussarbeit");
        let Some(project) = project_dir(&app) else {
            return;
        };
        if !script.is_file() || !skill.join("SKILL.md").is_file() {
            return;
        }
        let mut cmd = Command::new(py);
        cmd.arg(&script)
            .arg("--project")
            .arg(&project)
            .arg("--skill")
            .arg(&skill)
            .arg("--no-browser")
            .arg("--exit-on-eof")
            .env("PATH", &path)
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .env("PYTHONUNBUFFERED", "1") // the URL line must arrive at once, not when a pipe buffer fills
            .env("PYTHONIOENCODING", "utf-8")
            .env_remove("FISI_CLAUDE_UNSAFE")
            // The app keeps stdin open; if the app dies without cleanup, the server sees EOF and exits.
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::null());
        #[cfg(windows)]
        {
            use std::os::windows::process::CommandExt;
            cmd.creation_flags(0x0800_0000); // CREATE_NO_WINDOW
        }
        let Ok(mut child) = cmd.spawn() else { return };
        let Some(stdout) = child.stdout.take() else {
            let _ = child.kill();
            return;
        };
        *app.state::<Server>().0.lock().unwrap() = Some(child);

        std::thread::spawn(move || {
            let mut lines = BufReader::new(stdout).lines();
            // First line: "FISI-Oberfläche läuft: http://127.0.0.1:PORT/#t=TOKEN"
            let url = lines.next().and_then(|l| l.ok()).and_then(|l| {
                let start = l.find("http://127.0.0.1:")?;
                Url::parse(l[start..].trim()).ok()
            });
            match url {
                Some(url) if url.host_str() == Some("127.0.0.1") => {
                    // Give the server a moment to accept connections, then switch the window.
                    std::thread::sleep(Duration::from_millis(200));
                    if let Some(win) = app.get_webview_window("main") {
                        let _ = win.navigate(url);
                    }
                }
                _ => stop(&app),
            }
            // Keep draining stdout so the server never blocks on a full pipe.
            for _ in lines {}
        });
    }

    pub fn stop(app: &AppHandle) {
        if let Some(mut child) = app.state::<Server>().0.lock().unwrap().take() {
            // SIGTERM first: the server then stops its running Claude jobs before it exits.
            #[cfg(unix)]
            {
                let _ = Command::new("kill")
                    .arg("-TERM")
                    .arg(child.id().to_string())
                    .status();
                for _ in 0..30 {
                    if matches!(child.try_wait(), Ok(Some(_))) {
                        return;
                    }
                    std::thread::sleep(Duration::from_millis(100));
                }
            }
            let _ = child.kill();
            let _ = child.wait();
        }
    }
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    let builder = tauri::Builder::default();
    #[cfg(desktop)]
    let builder = builder
        .manage(local::Server(std::sync::Mutex::new(None)))
        .setup(|app| {
            let handle = app.handle().clone();
            std::thread::spawn(move || local::start(handle));
            Ok(())
        });
    let app = builder
        .build(tauri::generate_context!())
        .expect("error while building the FISI app");
    app.run(|_handle, _event| {
        #[cfg(desktop)]
        if let tauri::RunEvent::Exit = _event {
            local::stop(_handle);
        }
    });
}
