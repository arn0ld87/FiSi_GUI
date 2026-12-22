# Fachgespräch – Simulation und Fragenkatalog

Rahmendaten (Dauer, Verhältnis zur Präsentation) stehen in `ihk-anforderungen.md`. Laut L-111 beziehen sich die Fragen auf das durchgeführte Projekt und die Dokumentation; Nachfragen zu fachlichen Aspekten und daraus folgenden Grundkenntnissen sind ausdrücklich erlaubt (V). Bewertet werden Fachhintergrund sowie Argumentation, Begründung und Gesprächsführung. Das Fachgespräch geht vom Projekt aus und vertieft von dort in die Fachthemen – Prüfer fragen, was sie in Doku und Präsentation stutzig gemacht hat.

## Ablauf der Simulation

1. Einstieg: offene Frage zum Projekt.
2. 6–8 Hauptfragen (Nachfragen zählen nicht mit; mehr passen nicht in die Zeit), gemischt aus den Kategorien unten, Schwerpunkt auf dem eigenen Projekt; mindestens je eine wirtschaftliche und eine Sicherheits-/Datenschutzfrage. Eigene Vorbereitung des Prüflings: `templates/fachgespraech-fragenkatalog.md`.
3. Eine Frage pro Nachricht. Nach jeder Antwort höchstens ein Satz Kurz-Feedback ohne die Lösung zu verraten; bei schwacher Antwort eine vertiefende Nachfrage („Warum?“, „Was passiert, wenn …?“, „Wie haben Sie das geprüft?“). Die richtige Antwort erst in der Auswertung.
4. Ende auf Wunsch oder nach den geplanten Fragen: Auswertung.

## Woher die Fragen kommen

Mindestens zwei Drittel der Hauptfragen hängen an einer Stelle der Grundlage und nennen sie (Kapitel, Zahl, Gerät). Ergiebig sind, in dieser Reihenfolge:

1. Widersprüche: Fazit gegen Testergebnis, Zahl im Text gegen Tabelle, Antrag gegen Dokumentation.
2. Entscheidungen ohne Grund: Gewicht, Schwellwert oder Produkt, das einfach dasteht.
3. Tests mit Lücke: Anforderung ohne Test, nur Gutfall, Ergebnis ohne Nachweis.
4. Grenzen, die der Prüfling selbst nennt: Was folgt daraus für den Betrieb?
5. Fachbegriffe, auf denen eine Entscheidung ruht.

Fragen aus den Kategorien unten füllen auf, was die Grundlage nicht hergibt.

**Nachbohren in drei Stufen,** höchstens zwei Nachfragen je Hauptfrage, jede an den Worten der letzten Antwort: (1) der Grund („Was heißt ‚besser‘ hier genau?“), (2) der Fehlerfall oder die Grenze („Und wenn dieser Server ausfällt?“), (3) die Grundlage dahinter („Wie merkt der Client das?“). Kommt nichts mehr, freundlich weitergehen; ein echter Ausschuss verbeißt sich nicht.

## Kategorien und Musterfragen

**Projektbezogen**
- Warum genau dieses Projekt? Was war der Auslöser?
- Welche Alternativen haben Sie verworfen und warum?
- Was hätten Sie anders gemacht?
- Wo sind Sie vom Zeitplan abgewichen und warum?
- Was haben Sie selbst gemacht, was andere?

**Technisch vertiefend** (aus den im Projekt verwendeten Technologien ableiten)
- Erklären Sie den Ablauf einer DHCP-Adressvergabe (DORA).
- Warum haben Sie /24 und nicht /23 gewählt? Wie viele Hosts passen hinein?
- Was ist der Unterschied zwischen Snapshot und Backup?
- Wie funktioniert das Quorum in Ihrem Cluster? Was passiert bei Ausfall eines Knotens?
- Wie trennt Ihr Firewall-Regelwerk die VLANs? Zeigen Sie die Regel für den Fall X.
- Welche Ports nutzt Dienst X und warum ist das relevant?

**Wirtschaftlich**
- Wie setzt sich Ihr Stundensatz zusammen? Woher stammt er?
- Ab wann amortisiert sich das Projekt? Was passiert, wenn die Einsparung nur halb so hoch ist?
- Warum war Open Source / Kauflizenz / Cloud wirtschaftlicher?

**Sicherheit und Datenschutz**
- Welche Schutzziele sind betroffen? Welcher Schutzbedarf?
- Wo liegen Passwörter/Schlüssel und wer hat Zugriff?
- Welche personenbezogenen Daten verarbeitet das System?

**Was wäre wenn / Transfer**
- Der Kunde verdoppelt die Nutzerzahl – was ändern Sie?
- Die Festplatte im Backup-Ziel fällt aus – was nun?
- Ein Ransomware-Angriff verschlüsselt das Netzlaufwerk – wie stellen Sie wieder her und wie lange dauert es?

## Prüferrollen

Vor dem Start schlägt der Skill passend zur Dokumentation zwei bis drei Rollen vor, der Prüfling wählt eine oder „gemischt“:

| Rolle | Schwerpunkt |
|---|---|
| fachlich-technisch | Technik, Protokolle, Architektur, Tests, Betrieb |
| wirtschaftlich | Kosten, Stundensatz, Amortisation, Alternativen, Nutzen für den Kunden |
| kritisch nachhakend | Widersprüche zur Doku, Begründungen, „Warum nicht …?“, Grenzen der Lösung |

Die Rolle ändert Auswahl und Ton der Fragen, nicht die Bewertung. Sie ist nicht die Rolle des Ausschusses in der Präsentation (`ihk-anforderungen.md` §7, „Präsentation: Zielgruppe“).

## Bewertungsskala je Frage

Bewertet wird der Stand nach eventuellen Nachfragen; die Einzelstufen dürfen in Klammern stehen.

| Stufe | Beschreibung |
|---|---|
| 3 – sicher | Fachlich korrekt, vollständig, Begriffe sicher, Bezug zum Projekt; bei Entscheidungs- und Bewertungsfragen dazu ein klares Urteil mit Grund und eine Grenze oder Alternative |
| 2 – solide | Im Kern korrekt, kleine Lücken oder ungenaue Begriffe |
| 1 – lückenhaft | Teilweise richtig, wesentliche Lücken, braucht Hilfe |
| 0 – nicht ausreichend | Falsch, keine Antwort oder Widerspruch zur eigenen Doku |

L-111 nennt zwei Kriterien: Beherrschung des Fachhintergrundes sowie Argumentation, Begründung und Gesprächsführung. Bewerte beide je Antwort einzeln mit 0 bis 3; als Stufe der Antwort gilt die niedrigere (Empfehlung, E). Bei reinen Wissensfragen („Erklären Sie DORA“) zählt für die Argumentation nur, ob die Erklärung geordnet und verständlich ist; Grenze oder Alternative verlangst du dort nicht.

**Anker** (fiktiv; Frage: „Warum sichern Sie auf einen eigenen Backup-Server und nicht auf das vorhandene NAS?“):

| Stufe | Antwort | Warum |
|---|---|---|
| 3 | „Das NAS steht im selben Raum wie die Server und hängt in derselben Domäne. Ein Verschlüsselungstrojaner hätte beides erreicht. Der eigene Server hat getrennte Konten und prüft die Sicherungen selbst. Gegen einen Brand hilft er allein nicht, dafür haben wir die Kopie in der Außenstelle.“ | Urteil, Grund aus dem Projekt, Grenze benannt |
| 2 | „Weil der Backup-Server deduplizieren und die Sicherungen prüfen kann, das NAS nicht.“ | richtig, aber ohne Bezug zum Risiko im Betrieb |
| 1 | „Das ist die bessere Lösung, die ist extra für Backups gemacht.“ | Richtung stimmt, kein Grund |
| 0 | „Ein RAID im NAS ist ja schon ein Backup.“ | fachlich falsch |

Eine knappe Antwort auf eine enge Frage ist kein Mangel: Bewertet wird, was gefragt war.

## Punkte je Antwort (nur für die Übungseinschätzung)

Die Stufe wird für die Einschätzung in Punkte übersetzt, innerhalb der Spanne nach Gesamteindruck: 3 → 92–100, 2 → 67–91, 1 → 30–66, 0 → 0–29. Der Mittelwert über alle Antworten ergibt die Note nach dem 100-Punkte-Schlüssel (`ihk-anforderungen.md` §7). Immer als **unverbindliche Übungseinschätzung** ausweisen.

## Auswertung (Format)

```
# Auswertung Fachgespräch-Simulation
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

| # | Frage (kurz) | Fach | Argumentation | Stufe | Punkte (0–100) | Was gut war | Was fehlte |
|---|---|---|---|---|---|---|---|

**Unverbindliche Übungseinschätzung:** Gesamt [Mittelwert] von 100 Punkten, das entspräche [Note] nach dem 100-Punkte-Schlüssel (`ihk-anforderungen.md` §7, L-PO § 24). Keine Prognose und keine Aussage über das Bestehen: Das echte Fachgespräch bewertet der Ausschuss zusammen mit der Präsentation, im Merkblatt ohne eigene Punkte (L-111).

## Wissenslücken
Je Lücke: Thema – kurze korrekte Erklärung (3–6 Sätze) – Lernempfehlung (Quelle/Übung)

## Widersprüche zur eigenen Dokumentation
## Tipps für das echte Gespräch
```

Tipps, die fast immer passen: Zugeben, wenn man etwas nicht weiß, und laut überlegen; Bezug zum eigenen Projekt herstellen; Fachbegriffe sauber verwenden; nicht über Themen spekulieren, die man nicht im Projekt hatte.
