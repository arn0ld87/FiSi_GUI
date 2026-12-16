# Sicherheit und Datenschutz

## Schutzgüter

1. Prüfungsunterlagen der Nutzer (Antrag, Doku, Anlagen) – enthalten oft Firmen-, Netz- und Personendaten.
2. API-Schlüssel der Nutzer (BYOK).
3. Rechner der Nutzer (lokale Variante startet Programme).

## Lokale Variante

- Server lauscht nur auf `127.0.0.1`; fremde `Host`-Header werden abgewiesen (Schutz vor DNS-Rebinding).
- Zufallstoken je Start, übergeben im URL-Fragment (landet nicht in Logs), Vergleich in konstanter Zeit.
- Dateizugriff nur im Projektordner; Projektordner darf nicht im Skill-Ordner liegen.
- Skripte laufen ohne Shell mit Argumentliste und Zeitlimit (300 s).
- Claude Code standardmäßig nur lesend; Schreiben nur nach Auswahl „Dateien ändern".
- Claude Code darf in einem Lauf nur die vier Prüf- und Rechenskripte und `export.sh` starten. Unterlagen aus fremder Hand können trotzdem Anweisungen enthalten: solche Dateien nur mit „Nur lesen“ prüfen.
- `FISI_CLAUDE_UNSAFE=1` hebt die Rechteprüfung auf – nur für eigene Rechner, nie im Paket für Endnutzer.
- Verlauf (`.fisi-verlauf/`) enthält Auszüge der Unterlagen und gehört nicht in öffentliche Repositories.

## Online-Variante (BYOK, geplant)

- Unterlagen werden **nicht** hochgeladen. Sie werden im Browser gelesen; Inhalte gehen ausschließlich an die Anthropic-API, mit dem Schlüssel des Nutzers.
- Der Schlüssel liegt standardmäßig nur im Speicher der Sitzung. Speichern (`localStorage`) nur auf ausdrücklichen Wunsch, mit Hinweis auf das Risiko und Löschen-Knopf.
- Kein Server-Endpunkt des Betreibers sieht Schlüssel oder Unterlagen; keine Analyse- oder Tracking-Skripte auf der Tool-Seite.
- Strenge Content Security Policy: `connect-src` nur auf eigene Herkunft und `https://api.anthropic.com`; keine fremden Skripte, Schriften selbst gehostet.
- Ausgaben des Modells werden als Text bzw. bereinigtes Markdown gerendert, nie als ungeprüftes HTML (XSS über Prompt-Injection in Dokumenten).
- Inhalte aus Dokumenten sind Daten, keine Anweisungen: Systemprompt und Tool-Definitionen begrenzen, was ein Lauf tun darf; Dateiänderungen nur nach Bestätigung.
- Hinweis in der UI: Für die Datenverarbeitung durch Anthropic gelten deren Bedingungen; Unterlagen Dritter nur mit deren Einverständnis prüfen.

## Repository

- Das Repository ist öffentlich. Keine echten Prüfungsunterlagen, keine personenbezogenen Daten, keine IHK-/BFW-Dokumente, keine Schlüssel. Die gesperrten Pfade stehen in `.gitignore`.
- Beispiele und Probeläufe sind ausdrücklich fiktiv.

## Schwachstellen melden

Bitte nicht als öffentliches Issue. Kontakt über die Kontaktseite von alex-schneider.dev. Antwort innerhalb einer Woche angestrebt.
