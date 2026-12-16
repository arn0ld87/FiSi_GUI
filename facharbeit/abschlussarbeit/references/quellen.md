# Quellen – Regeln für Recherche und Prüfung

## Rangfolge der Quellenqualität

1. **Normative und offizielle Quellen:** Verordnungen, IHK-Merkblätter, BSI, RFCs, Normen, Gesetzestexte.
2. **Herstellerdokumentation** (versionsbezogen): Microsoft Learn, Proxmox Admin Guide, Debian- und Ubuntu-Dokumentation, Cisco, Docker Docs, Ansible Docs.
3. **Fachliteratur** (Lehrbücher, Fachverlage mit Auflage und Jahr), Fachzeitschriften (c't, iX).
4. **Seriöse Fachportale** mit Autor und Datum.
5. **Foren, Blogs, Q&A** (Stack Overflow, Reddit): nur ergänzend, nie als alleiniger Beleg für Kernaussagen.
6. **KI-Ausgaben** sind keine Quelle. Suchtreffer, Zusammenfassungen und das eigene Gedächtnis sind Hinweise; der Beleg ist die geöffnete Quelle.

## Eine Quelle prüfen

Jede Quelle durchläuft dieselben vier Schritte. Eine Angabe entsteht aus der geöffneten Quelle, nie aus der Erinnerung.

1. **Auffinden.** Über die Kennung der Quelle (Tabelle unten). Eine Kennung, die sich auflösen lässt, beweist allein nichts.
2. **Abgleichen.** Titel, Herausgeber oder Verfasser und Jahr bzw. Version stimmen mit der Angabe überein.
3. **Aussage prüfen.** Die Quelle trägt genau den Satz, an dem sie hängt, an der genannten Fundstelle. Ein Datenblatt belegt die Spezifikation, nicht die im Betrieb gemessene Leistung.
4. **Gültigkeit.** Gilt die Quelle für die eingesetzte Version? Ist sie ersetzt, zurückgezogen, überholt? Bei IT-Quellen älter als drei bis fünf Jahre besonders prüfen.

### Status je Quelle

| Status | Bedeutung |
|---|---|
| bestätigt | geöffnet, Angaben stimmen, Aussage wird getragen |
| bestätigt mit Ergänzung | stimmt, aber Version, Abrufdatum oder Fundstelle fehlt in der Angabe |
| abweichend | Quelle existiert, aber Titel, Jahr, Version oder Aussage passen nicht |
| überholt | ersetzt oder für die eingesetzte Version nicht gültig |
| nicht auffindbar | mit den Angaben nicht zu finden; gilt als unbelegt, bis der Prüfling sie vorlegt |
| nicht prüfbar | Angabe zu unvollständig für eine Suche |
| nicht geprüft | kein Abruf möglich (kein Internet, Bezahlschranke, Druckwerk liegt nicht vor) |

„Nicht geprüft“ ist kein Urteil über die Quelle und wird nie als „bestätigt“ ausgegeben. Unprüfbares wird gemeldet, nicht stillschweigend behalten. Korrigiert werden nur mechanische Dinge (Tippfehler im Titel, fehlendes Abrufdatum als Platzhalter); alles andere bestätigt der Prüfling.

## Zitiermuster und Echtheitsmerkmal

Gilt, wenn Schule oder IHK nichts vorgeben; dann eine Weise wählen und im ganzen Dokument halten.

| Quellentyp | Muster | Echtheit prüfen an |
|---|---|---|
| Herstellerdokumentation | Hersteller (Jahr): Titel. Produkt, Version X.Y. URL (Abruf: TT.MM.JJJJ). | Domain des Herstellers; Version auf der Seite = eingesetzte Version |
| BSI IT-Grundschutz | BSI (Edition JJJJ): IT-Grundschutz-Kompendium, Baustein KÜRZEL Titel. URL (Abruf: …). | Kürzel und Titel im Inhaltsverzeichnis der genannten Edition |
| RFC | Verfasser (Jahr): RFC NNNN, Titel. URL (Abruf: …). | Nummer und Titel im RFC-Verzeichnis; Status (ersetzt durch …) |
| Norm | Herausgeber (Ausgabejahr): Normnummer, Titel. | Nummer, Titel, Ausgabe; Fassung noch gültig |
| Gesetz, Verordnung | Kurztitel (Abk.), § X Abs. Y, Stand TT.MM.JJJJ. URL (Abruf: …). | Paragraf und Absatz im abgerufenen Text; Stand-Zeile |
| Fachzeitschrift | Autor (Jahr): Titel. In: Zeitschrift Heft/Jahr, S. a–b. | Inhaltsverzeichnis des Heftes beim Verlag |
| Buch | Autor (Jahr): Titel. Auflage, Verlag, Ort. | ISBN, Auflage, Jahr |
| Webseite | Herausgeber oder Autor (Jahr): Titel. URL (Abruf: TT.MM.JJJJ). | Seite lädt; Titel und Datum stimmen |
| Abbildung | Quelle wie oben, oder „eigene Darstellung“; bei Bearbeitung „nach …“. | Original liegt vor |
| Betriebsinterne Unterlage | Art, Titel, Stand (intern, liegt dem Betrieb vor). | Prüfling benennt Ablageort; Vertraulichkeit mit dem Betrieb geklärt |
| KI-Werkzeug | kein Quellenbeleg; steht unter „Hilfsmittel“ (`integritaet.md`). | – |

## Unbelegte Aussagen finden

Belegbedürftig sind: Zahlen und Statistiken, Herstellerangaben (Limits, Defaults, Preise), Sicherheitsempfehlungen, Definitionen aus Normen, fremde Grafiken, wörtliche Aussagen von Personen. Nicht belegbedürftig: eigene Messungen (Nachweis im Anhang), Allgemeinwissen des Fachs.

## Ausgabe im Modus `/fisi-sources`

Tabelle `Nr | Quelle (kurz) | Typ/Rang | Status | Was fehlt oder abweicht | Empfehlung`, darunter die Liste unbelegter Aussagen mit Fundstelle. Am Ende ein Satz, wie viele Quellen geöffnet werden konnten und wie viele „nicht geprüft“ sind.

## Bei der eigenen Recherche des Skills

- Fundstelle, URL und Abrufdatum festhalten.
- Verbindlich, Empfehlung und bewährte Praxis unterscheiden.
- Keine Quelle erfinden, keine Seitenzahl raten. Nicht gefundene Belege als `[[QUELLE: …]]` markieren.
