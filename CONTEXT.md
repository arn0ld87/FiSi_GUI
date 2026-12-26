# FiSi GUI

Begriffe, die in Oberfläche, Code, Issues und Dokumentation dasselbe bedeuten sollen. Nur ein Glossar, keine Beschreibung der Umsetzung.

## Oberfläche

**Ansicht**:
Eine Seite der App mit eigenem Titel und eigener Adresse, zum Beispiel „Rechner“ oder „Verlauf“. Es ist immer genau eine Ansicht offen.
_Vermeiden_: Seite, Screen, Tab, Panel

**Phase**:
Ein Abschnitt der Facharbeit von „Antrag“ bis „Fachgespräch“. Jede Phase hat eine eigene Ansicht mit ihren Prüfungen und KI-Aufgaben.
_Vermeiden_: Schritt (das ist eine einzelne Aufgabe innerhalb einer Phase), Etappe

**Fahrplan**:
Die Ansicht, die den nächsten Schritt nennt, dazu Termine und Checkliste. Was dort erledigt ist, heißt **Fortschritt**.
_Vermeiden_: Dashboard, Übersicht, Roadmap

**Betriebsart**:
Eine der Formen, in denen das Programm läuft: Web-Version, App für Windows und Linux, App für macOS. Der lokale Server ist ihr Unterbau und wird nur beim Entwickeln direkt gestartet. Was welche kann, steht unter [Betriebsarten](ARCHITECTURE.md#betriebsarten).
_Vermeiden_: Plattform, Edition; „Version“ nur im festen Namen „Web-Version“

## Unterlagen

**Projektordner**:
Der Ordner mit den Unterlagen eines Prüflings, mit dem der lokale Server arbeitet. Er liegt nie im Skill-Ordner. Die Web-Version hat keinen, dort heißt es „Deine Dateien“.
_Vermeiden_: Workspace, Arbeitsverzeichnis

**Projektakte**:
Die Datei `projektakte.md` mit Fakten, Entscheidungen, Zahlen und offenen Punkten. Sie ist Arbeitsgrundlage und wird nicht abgegeben.
_Vermeiden_: Notizen, Projekttagebuch (das ist eine eigene Vorlage)

**Angabe-Status**:
Wie sicher ein Eintrag der Projektakte ist: `BELEGT` (Nachweis vorhanden), `ANGABE` (vom Prüfling gesagt, ohne Nachweis) oder `OFFEN` (fehlt). `BELEGT` setzt nur der Prüfling.
_Vermeiden_: bestätigt, verifiziert

**Platzhalter**:
Eine offene Stelle im Text in doppelten eckigen Klammern: `[[OFFEN: …]]`, `[[NACHWEIS: …]]`, `[[QUELLE: …]]` oder `[[PRÜFEN: …]]`.
_Vermeiden_: TODO, Lücke, Marker

**Projekt-Sicherung**:
Eine JSON-Datei mit allen Dateien, dem Fortschritt und dem Verlauf aus der Web-Version, zum Sichern und für den Gerätewechsel.
_Vermeiden_: Backup, Export (das ist die Ausgabe als PDF, DOCX oder HTML)

## Prüfen

**Prüfung**:
Ein Lauf eines Prüfskripts über eine Datei. Sie arbeitet mit festen Regeln, ohne KI und auf dem Gerät.
_Vermeiden_: Scan, Test; Review (das ist ein KI-Modus)

**Befund**:
Eine Stelle, die einer Prüfung aufgefallen ist, mit Regel, Zeile und Gewicht. Kein Befund heißt nicht „bestanden“.
_Vermeiden_: Fehler, Mangel, Warnung

**KI-Befund**:
Ein Befund aus einem KI-Modus. Er hat eine Priorität statt eines Gewichts und bleibt offen, bis der Prüfling ihn erledigt oder verwirft.
_Vermeiden_: Befund ohne Zusatz, wenn beide Arten vorkommen

**Aufgabe**:
Befunde derselben Art aus einem Kapitel, zusammengefasst zu einem Arbeitsauftrag im Fahrplan. Sie ist erledigt, wenn die nächste Prüfung sie nicht mehr findet.
_Vermeiden_: Ticket, To-do

**Gewicht**:
Wie ein Befund für das Ergebnis der Prüfung zählt: `immer`, `strict` (nur in der strengen Prüfung) oder `hinweis` (nie).
_Vermeiden_: Schweregrad; Stufe (das ist etwas anderes)

**Stufe**:
Worauf sich eine Vorgabe stützt: V (Verordnung oder IHK-Vorgabe), P (Prüferpraxis der festgelegten Kammer, bisher nur für Leipzig belegt; bei Befunden P-A für Ablehnungs- und P-H für Hinweisgründe) oder E (Empfehlung). NV heißt: nicht verifiziert.
_Vermeiden_: Gewicht, Priorität

**Festgelegte Kammer**:
Die IHK, die der Prüfling für sein Projekt gewählt hat, gespeichert als Schlüssel (`koeln`), oder „Andere Kammer“ (`allgemein`). Sie wird nie aus dem Text abgeleitet.
_Vermeiden_: erkannte Kammer, Standardkammer

**Profil**:
Was für einen Beruf (Stundenrahmen aus der Verordnung) oder eine Kammer (Seitenzahlen, Fristen, Bewertungsraster, Prüferpraxis) gilt.
_Vermeiden_: Konfiguration, Einstellungen, Preset

## KI

**Modus**:
Eine Aufgabe, die der Skill für die KI beschreibt, zum Beispiel „Antrag schreiben“ oder „Fachgespräch üben“.
_Vermeiden_: Prompt (eigener Begriff), Funktion, Befehl

**Prompt**:
Der Text, der aus Modus, gewählten Dateien, Rollen und Anliegen entsteht und einen Lauf startet.
_Vermeiden_: Auftrag, Anfrage; Anliegen (das ist nur, was der Prüfling selbst schreibt)

**Lauf**:
Eine Anfrage an die KI in einem Modus, vom Start bis zur Antwort. Rückfragen setzen das Gespräch fort.
_Vermeiden_: Job (nur im Code und in der API), Session, Chat

## KI-Zugang (Web-Version)

**Endpunkt**:
Die Basis-URL, die der Nutzer für seinen KI-Zugang einträgt, zum Beispiel `https://mein-server.example/v1`.
_Vermeiden_: Server-Adresse, API-URL, Host

**Ursprung**:
Schema, Host und Port eines Endpunkts, ohne Pfad. Der API-Key gehört zu genau einem Ursprung.
_Vermeiden_: Domain, Server

**Schnittstelle**:
Das Format, in dem die App mit dem Endpunkt spricht: OpenAI-kompatibel oder Anthropic. Ein Ursprung kann beide anbieten.
_Vermeiden_: Anbieter, Provider, API-Typ

**API-Key**:
Der Schlüssel, mit dem sich der Nutzer an seinem Endpunkt ausweist. Er liegt nur auf dem Gerät und gilt nur für den Ursprung, für den er eingegeben wurde.
_Vermeiden_: Token, Passwort, Zugangsdaten
