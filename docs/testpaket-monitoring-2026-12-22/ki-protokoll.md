# KI-Protokoll

## Tatsächlicher KI-Einsatz

Das gesamte Testpaket wurde am 22.12.2026 mit Claude (Modell `claude-opus-5-6`) in Claude Code geschrieben. Das gilt für alle Texte, Zahlen, die beiden Abbildungen und die Musterantworten. Kein Text stammt von einem echten Prüfling.

| Datei | Was die KI gemacht hat | Wie geprüft |
|---|---|---|
| `projekt/projektantrag.md` | vollständig erstellt | `check_antrag.py` |
| `projekt/betriebliche-freigabe.md` | vollständig erstellt | Sichtprüfung |
| `projekt/wirtschaftlichkeit.md`, `nutzwertanalyse.csv` | Werte erfunden, gerechnet mit dem Skript der App | `wirtschaftlichkeit.py` |
| `projekt/projektakte.md` | vollständig erstellt | Abgleich mit Antrag und Doku |
| `projekt/projektdokumentation.md` | vollständig erstellt, Mängel absichtlich eingebaut | `check_doc.py`, Export als PDF, DOCX und HTML |
| `projekt/anlagen/*.png` | als SVG gezeichnet und umgewandelt | Sichtprüfung |
| `fachgespraech-uebung.md` | Fragen und Antworten erstellt | Sichtprüfung |

Technische Aussagen zu Checkmk (Debian 12, Paket Raw 2.4.0, Agent auf TCP 6556, SNMPv3) wurden am Handbuch 2.4.0 geprüft, die SMS-Methode über `smstools` an einem Beitrag im Checkmk-Forum. Aussagen zu Zabbix und PRTG sind nicht nachgeprüft und dienen nur der Geschichte.

Die Dateien in `ki-laeufe/` sind Antworten der App (Modi Review, Kritischer Prüfer, Fachgespräch, 22.12.2026, über Claude Code). Die Antworten von „Jonas“ im Fachgespräch hat ebenfalls Claude geschrieben.

## KI-Einsatz innerhalb der Geschichte

Jonas benutzt KI an drei Stellen. Zwei davon sind in der Doku gekennzeichnet.

| Fiktives Datum | Stelle | Eingabe |
|---|---|---|
| 28.04.2027 | Kapitel 1.3 | „Schreib mir einen kurzen Absatz, warum wir eine Überwachung für unsere Server brauchen. Im November war die ERP-Platte voll und der Versand stand 3,5 Stunden. Wir brauchen etwa 7 Stunden im Monat für Störungssuche und Kontrollen. Bitte sachlich und nichts dazuerfinden.“ |
| 05.05.2027 | Kapitel 8.2 | „Prüfe nur Rechtschreibung und Grammatik, ändere den Inhalt nicht: …“ |
| 10.05.2027 | Fachgespräch | „Du bist Prüfer im IHK-Fachgespräch für Fachinformatiker Systemintegration. Stell mir nacheinander Fragen zu meiner Doku. Warte immer auf meine Antwort und sag mir danach, was gefehlt hat.“ |
