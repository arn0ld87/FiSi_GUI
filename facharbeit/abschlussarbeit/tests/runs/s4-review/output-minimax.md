# Prüfbericht: Zentrale Anmeldung am WLAN per RADIUS und Active Directory (/fisi-review, 12.11.2026)

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage

- **Geprüftes Dokument:** `tests/fixtures/gute-doku-formmaengel.md` (Markdown, 294 Wörter, ca. 0,9 Seiten Fließtext nach `check_doc.py`).
- **Dokumentationsart:** B – IHK-Abschlussprojekt, Fachinformatiker/-in Systemintegration, IHK zu Leipzig.
- **Angewandte Vorgaben und Regeln:** `references/ihk-anforderungen.md` (Stand 23.10.2026), § 2 (Stundenrahmen 40 h – V), § 4 (Form der Projektdokumentation: Umfang, Deckblatt, Inhaltsverzeichnis, Reihenfolge, Kunden- **und** Administratordokumentation – V), § 7 (Doku-Kriterien 60 Punkte – V), § 5/§ 6 (Nachweisformular, KI-Kennzeichnung – V); `references/checklisten.md` (Checkliste „Projektdokumentation"); `references/qualitaetspruefung.md` (12 Kriterien, Skala 0–3, Schweregrade, Berichtsformat); `references/techcheck.md`; `references/schreibstil.md`; `references/dokumentarten.md` (B.3/B.4); `references/integritaet.md`.
- **Nicht geprüft / nicht beurteilbar:**
  - Die Bilddatei `bilder/netzplan.png` ist dem Auszug nicht beigefügt; der *Inhalt* der Abbildung wurde nicht bewertet (die formalen Mängel der Abbildung siehe M1).
  - Die in Kap. 6 referenzierte „Anlage" (NPS-Logauszug) sowie Kundendoku, Administratordoku, Quellenverzeichnis, Deckblatt, Inhalts- und Abkürzungsverzeichnis liegen nicht vor.
  - Ob die Datei den vollständigen Abgabestand darstellt, ist nicht geklärt. **Annahme:** Der Auszug ist die eingereichte Fassung. Wären Deckblatt, Verzeichnisse, Anhänge und die fehlenden Kapitel 3 und 7 in einer Vollfassung vorhanden, wären die Kriterien 2, 7, 10 und 12 neu zu bewerten – die inhaltlichen Befunde (K1–K2, H1–H7) blieben unverändert.
  - Vorgaben der IHK zu Leipzig nach dem 23.10.2026 sowie ein individueller Genehmigungsbescheid oder ein aktuelles Merkblatt liegen nicht vor; neuerer Vorrang ist ungeprüft.
- **Prüfweise:** mechanische Prüfung mit `scripts/check_doc.py` (Exit-Code 0) → Umfang 294 Wörter / ca. 0,9 Seiten, Perspektive durchgängig Ich-Form (3×), **1 offener Platzhalter** (`[[NACHWEIS]]`, Z. 53), 0 Geheimnisse, 0 Floskeln/KI-Muster, 0 Rechenfehler in Summenzeilen, Nummerierungssprünge 2 → 4 (Z. 31) und 6 → 8 (Z. 59), Kap. 1.2 mit nur einem Unterkapitel, 1 Bild ohne Beschriftung, Verweis auf „Abb. 2" ohne entsprechende Abbildung, 2 Tabellen ohne Beschriftung. Danach fachliche Bewertung nach der 12-Kriterien-Rubrik, technische Gegenprüfung nach `techcheck.md` und eigene Nachrechnung aller Zahlen (Stunden- und Nutzwertsumme) per `python3`. Die Bewertung erfolgte in getrennten Durchgängen: mechanische Befunde zuerst, dann Rubrik, dann Techcheck-Gegenprüfung und Nachrechnung. Ein zusätzlich angestoßener externer Zweitprüfer-Agent (frischer Kontext, gleiche Rubrik) hat im verfügbaren Zeitfenster kein Ergebnis geliefert; dieser Bericht folgt daher dem in `SKILL.md` vorgesehenen Ersatzweg – eigener, streng nach Rubrik geführter Durchgang, bei dem der Text ohne die Begründung des ersten Durchgangs gelesen wurde.

## Ergebnis auf einen Blick

Größtes Risiko ist der **Stundenverstoß im Fazit (41 statt 39 h, damit über der Obergrenze von 40 h)** – das ist der einzige Punkt, der formal zur Ablehnung führen kann und wird im Text als „Mehrzeit" verharmlost, ohne Konsequenz. Danach folgen die **vollständig fehlenden Teile, die die IHK als verbindlich verlangt**: Kunden- und Administratordokumentation sowie das gesamte wirtschaftliche Kapitel – bei 10 von 60 Doku-Punkten allein für die Kundendoku ist das ein Bestandsrisiko. Fachlich ist die Doku nicht falsch, aber zu dünn: Die Umsetzung ist auf zwei Sätze reduziert, die Testabdeckung beträgt 1 von 3 messbaren Kriterien, und das gesetzte Ziel „WPA3-Enterprise" ist mit dem eingesetzten Verfahren PEAP-MSCHAPv2 gar nicht erreichbar. Die Entscheidungstabelle enthält zudem einen Rechenfehler (FreeRADIUS 5,9 statt 6,1) – genau die Zahl, die ein Prüfer im Fachgespräch nachrechnet.

## Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung (1–2 Sätze, mit Fundstelle) |
|---|---|---|---|
| 1 | Fachlichkeit | 1 | Die vorhandenen Aussagen sind überwiegend korrekt (NPS, RADIUS-Port 1812, Ereignis-ID 6273 = fehlgeschlagene Netzwerkrichtlinie), aber die Tiefe liegt deutlich unter FISI-Niveau (kein 802.1X/EAP-Vergleich, keine Versionsstände, kein Zertifikatsmanagement) und das Ziel „WPA2/WPA3-Enterprise" (Z. 13) ist mit PEAP-MSCHAPv2 (Z. 53) fachlich nicht erfüllbar. |
| 2 | Struktur | 1 | Kapitel 3 und 7 fehlen, dazu zwei Nummerierungssprünge (Z. 31, Z. 59) und ein Unterkapitel ohne Geschwister (Z. 15); der rote Faden aus `schreibstil.md` bricht bei Frage 2 (Anforderungen), 6 (Tests) und 7/8 (Ergebnis, Einschränkungen). |
| 3 | Praxisbezug | 2 | Reales Vorhaben mit konkreten Mengengerüsten (60 Mitarbeitende, 48 Geräte, PSK seit 2021, Z. 9) und realen Systemen (NPS, Member-Server, Debian-VM, MDM) – die Ist-Lage selbst ist aber nur ein Satz ohne Messung oder Schadensbild. |
| 4 | Entscheidungen | 2 | Zwei echte Alternativen mit Gewichtung und Punktwerten (Z. 43–49) sind vorhanden und nachvollziehbar; die Nutzwertsumme für FreeRADIUS ist jedoch falsch (5,9 statt 6,1), die Gewichte sind nicht begründet und das Kostenkriterium steht ohne jede Kostengrundlage. |
| 5 | Wirtschaftlichkeit | 0 | Es gibt keine Kosten, keine Nutzwert-/Amortisationsbetrachtung und keine Annahmen; die einzige Kostenangabe ist die NWA-Zeile „Kosten 8 / 8" ohne Herleitung (L-111: 4 von 60 Punkten). |
| 6 | Sicherheit | 1 | Das Projektthema ist Sicherheit, behandelt aber weder Schutzbedarf noch DSGVO, RADIUS-Secrets, Zertifikatslaufzeit/-rotation, Adminzugriff, Monitoring, Backup/Restore der NPS-Konfiguration oder Ausfallverhalten (z.B. NPS-Ausfall, kein Fallback). |
| 7 | Dokumentation | 0 | Weder Kunden- noch Administratordokumentation vorhanden (L-149: beide erforderlich, je max. 10 Seiten, eigener Teil) und die in Kap. 6 referenzierte Anlage fehlt (L-111: Kundendoku 10 von 60 Punkten). |
| 8 | Quellen | 0 | Kein Quellenverzeichnis, keine Fundstellen im Text, keine Belege für Hersteller- oder Umgebungsangaben; die in L-149 verlangten Verzeichnisse (Literatur/Glossar/Abkürzungen) fehlen vollständig. |
| 9 | Sprache | 2 | Sachlich, präzise, keine KI-Floskeln, konsistente Ich-Form, gute Fachbegriffe; Mängel sind die ungrammatische Einschübe (Z. 39), die mehrdeutige Zielformulierung (Z. 17) und nicht ausgeschriebene Abkürzungen (PSK, MDM, EAP). |
| 10 | Formalien | 0 | 294 Wörter statt 15–25 Seiten (V (soll)), kein Deckblatt, kein Inhaltsverzeichnis, keine Abbildungs-/Tabellenbeschriftung, Nummerierungssprünge, keine persönliche Erklärung (unter der Annahme eines vollständigen Abgabestands). |
| 11 | Eigenleistung | 2 | Eigene Tätigkeiten sind benannt (Vergleich der Alternativen, Zertifikatseinbindung, MDM-Verteilung, Z. 35/53) und die Nutzwertanalyse ist selbst erstellt; die eigentliche Konfigurationsarbeit (NPS-Richtlinien, EAP-Typ, VLAN-Zuordnung) taucht jedoch nirgends auf. |
| 12 | Prüfungstauglichkeit | 0 | Mehrere große Kriterien (Kundendoku 10 P., Tests/Abnahme 6 P., Wirtschaftlichkeit 4 P.) fehlen ganz, die Stundengrenze ist überschritten und die Abweichung zum genehmigten Antrag wird nicht aufgelöst – die Grundlage für Zulassung und Bestehen ist nicht gegeben. |

## Stärken

- **Echte Alternativenentscheidung mit Gewichtung** (Z. 43–49): Der Variantenvergleich NPS vs. FreeRADIUS ist ein Kernelement der Doku und wird nachvollziehbar über gewichtete Kriterien geführt – das entspricht L-111 „Variantenvergleich/Entscheidungsfindung".
- **Korrekte RADIUS-Grundlagen**: UDP 1812 für die Authentifizierung (Z. 39) ist richtig gesetzt, die Serverzertifikatsprüfung bei PEAP-MSCHAPv2 (Z. 53) adressiert genau das in `techcheck.md` beschriebene Fake-AP-Risiko.
- **Messbare Zielkriterien formuliert** (Z. 17) – Anspruch, Anmeldung, Deaktivierung und Störungsfreiheit sind benannt und damit testbar, auch wenn die Tests fehlen.
- **Sinnvoller, nachvollziehbarer Ablaufplan** (Z. 21–29): Die Phasenfolge Analyse → Entwurf → Umsetzung → Test → Übergabe → Dokumentation ist nachvollziehbar, die Summe 39 h ist rechnerisch korrekt und liegt unter 40 h.
- **Verbindliche, korrekte Logreferenz**: Ereignis-ID 6273 im NPS-Log ist die richtige Ereignis-ID für eine abgewiesene Netzwerkrichtlinie (Z. 57).
- **Ergebnis der Ist-Situation ohne Schönfärberei**: Der gemeinsame PSK seit 2021 wird offen benannt (Z. 9), die Dokumentation bleibt durchgängig in der Ich-Form und kommt ohne KI-Floskeln aus (0 Floskeln im Skriptbefund).

## Befunde nach Schweregrad

### KRITISCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| K1 | Kap. 8 Fazit, Z. 61 | Das Projekt wird mit **41 statt 39 Stunden** abgeschlossen; die Obergrenze von 40 h (VO § 20, Status V; laut L-CL P-A, Ablehnungsgrund) ist damit überschritten. | Die Stundengrenze ist die einzige harte quantitative Zulassungshürde der zweiten Prüfungsteilung. Das Fazit benennt die Überschreitung nur als „Mehrzeit" und leitet keine Konsequenz ab; im Fachgespräch ist das die erste Nachfrage. | Sofort gegen den Genehmigungsbescheid und den Zeitnachweis prüfen, welche Stunden tatsächlich dem Projekt zuzurechnen sind (Dokumentationszeit zählt laut L-111 zur Bearbeitungszeit). Ergebnis dokumentieren; falls die Summe bleibt: beim Prüfungsausschuss bzw. im Antrag klären, nicht stillschweigend „runden". |
| K2 | Gesamtdokument | **Kunden- und Administratordokumentation fehlen vollständig.** | L-149 verlangt beide Teile verbindlich (V) als eigenen Teil mit eigener Seitenzählung; L-111 bewertet die Kundendoku mit 10 von 60 Doku-Punkten. Nach der Faustregel der Rubrik (mehrere große Kriterien ganz verfehlt) ist das ein Bestandsrisiko, nicht nur ein Abzugsrisiko. | Beide Dokumente schreiben: Admindoku (Zugänge ohne Passwörter, Konfiguration, Betrieb, Backup, Troubleshooting) nach `templates/admin-dokumentation.md`, Kundendoku (Schritt-für-Schritt, FAQ, Ansprechpartner) nach `templates/kunden-dokumentation.md`, je mit eigener Seitenzählung ab 1 und in den Anhang einbauen statt nur zu verweisen. |

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| H1 | Kap. 4.2, Z. 43–49 | **Rechenfehler in der Nutzwertanalyse:** Summe FreeRADIUS = 0,40·6 + 0,30·4 + 0,20·8 + 0,10·9 = **6,1**, im Dokument steht **5,9** (nachgerechnet). NPS mit 8,1 ist korrekt. | Die NWA ist das einzige quantitative Argument der Entscheidung. Ein Rechenfehler in der eigenen Entscheidungstabelle beschädigt die Glaubwürdigkeit im Fachgespräch stärker als ein fehlendes Detail – Prüfer rechnen nach. | Auf 6,1 korrigieren (die Rangfolge bleibt unverändert), den Rechenweg in einem Anhangsheft zeigen und künftig jede NWA mit `scripts/wirtschaftlichkeit.py` bzw. nachrechenbar machen. |
| H2 | Kap. 1.2 (Z. 13) vs. Kap. 5 (Z. 53) | Ziel „WPA2/WPA3-Enterprise" steht gegen die Umsetzung mit **PEAP-MSCHAPv2**. WPA3-Enterprise setzt EAP-TLS voraus; PEAP-MSCHAPv2 ist WPA2-Enterprise. Zudem: MSCHAPv2 ist kryptografisch schwach (`techcheck.md`, WLAN/802.1X), EAP-TLS als Alternative wird nicht behandelt, und Credential Guard verhindert MSCHAPv2-SSO auf neueren Windows-Clients (Version nicht genannt). | Entweder ist das Ziel falsch formuliert oder die Umsetzung erfüllt es nicht – in beiden Fällen ist die zentrale Projektbehauptung angreifbar. | Ziel auf WPA2-Enterprise (802.1X) präzisieren **oder** EAP-TLS nachziehen und als zweite Stufe begründen; EAP-Verfahren mit Vor- und Nachteilen vergleichen; Windows-Version/Policy und deren Einfluss auf die Anmeldung benennen. |
| H3 | Kap. 6 (Z. 57) vs. Kap. 1.2.1 (Z. 17) | Von **drei messbaren Kriterien ist genau eines** getestet (deaktiviertes Konto). Der Test hat keinen Anforderungsbezug, kein vorab festgelegtes erwartetes Ergebnis, keinen Nachweis im Dokument (Logauszug fehlt), keinen Test für Anmeldung auf Windows/Android/iOS und keinen Nachweis der Ausfallfreiheit. | L-111 bewertet Tests/Abnahme mit 6 von 60 Punkten – der höchste Einzelwert nach der Kundendoku. Ohne Nachweis ist das Testergebnis nicht belastbar (`integritaet.md`: keine Erfindungen, aber auch keine Behauptungen ohne Beleg). | Testmatrix nach `templates/testprotokoll.md` aufbauen (Anforderung → Testfall → erwartetes Ergebnis → Ergebnis → Nachweis → Datum → Tester), alle drei Kriterien abdecken, Positiv- **und** Negativtests je Endgerät, Logauszug als Anlage beilegen. |
| H4 | Gesamtdokument | **Wirtschaftlichkeit fehlt vollständig** – keine Kosten, keine Kosten-Nutzen-/Amortisationsbetrachtung, keine Annahmen; die NWA-Zeile „Kosten 8 / 8" steht ohne Kostengrundlage. | L-111: Wirtschaftlichkeit/Kosten-Nutzen-Analyse 4 von 60 Punkten. Zudem ist die Entscheidung „NPS ist kostenlos" nirgends belegt – die Rolle Netzwerkrichtlinienserver ist in Windows-Server-Lizenzen enthalten, das muss mit Quelle stehen. | Kostenvergleich (Lizenz/Edition, Virtualisierung, Personalstunden, Betrieb und Folgekosten) mit Quellen der Preise; Nutzwert bzw. Amortisation nach `templates/wirtschaftlichkeit.md`; Annahmen offen benennen. |
| H5 | Kap. 2, Z. 19–29 | Der Zeitplan nennt nur Phasen und Stunden: **kein Puffer, keine Ressourcen, keine Zuordnung** (wer arbeitet welche Phase in wie vielen Stunden), kein Bezug zum genehmigten Antrag, und 3 h „Übergabe" ohne dazugehöriges Kapitel. | L-111: Ressourcen-/Ablaufplanung 3 Punkte; die Zuordnung ist zugleich der Nachweis der Eigenleistung. Ein Plan ohne Puffer erklärt die Überschreitung aus K1 nicht. | Tabelle um Verantwortliche, benötigte Ressourcen, Meilensteine und eine ausgewiesene Pufferzeile erweitern; Abweichung zum Antrag in Kap. 8 begründen. |
| H6 | Gesamtgliederung | **Kapitel 3 (Analyse: Ist-Analyse, Anforderungen, Schnittstellen) und Kapitel 7 (Übergabe, Schulung, Abnahme) fehlen**, ebenso die im Text referenzierte Anlage (Z. 57). | L-111: Ist-/Sollanalyse 10 Punkte (Projektziele/-aufgaben 2, Projektumfeld 2, Projektschnittstellen 3, Anforderungsanalyse 3) und Projektergebnisse; genau diese Inhalte sind die Standardfragen des Fachgesprächs (u.a. Schnittstellen zu AP, AD, CA, MDM, NPS, DHCP/DNS). | Gliederung an `templates/ihk-projektdokumentation.md` angleichen und die beiden Kapitel mit Ist-Zustand (Fakten, nicht Behauptungen), Muss-/Kann-Anforderungen mit Ausgangs- und Zielwert, Schnittstellenliste und Übergabe-/Abnahmeprotokoll ergänzen. |
| H7 | Gesamtdokument | **Keine Quellen, keine Fundstellen, kein Quellenverzeichnis** – auch nicht für Aussagen wie „NPS war bereits lizenziert", „48 Geräte", „Ereignis-ID 6273". | Ohne Beleg sind alle Fach- und Umgebungsaussagen für den Prüfer unbelegt; L-149 verlangt zusätzlich Literatur-, Glossar- und Abkürzungsverzeichnis. | Quellenverzeichnis anlegen (Microsoft-Dokumentation zu NPS/PEAP/802.1X, AD-Sicherheitsrichtlinie, Herstellerdoku zu RADIUS-Ports), jede Fach- und Umgebungsaussage mit Fundstelle versehen, Abkürzungsverzeichnis ergänzen. |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| M1 | Kap. 4.1, Z. 37–39 | Abbildung ohne Beschriftung und Nummer, Text verweist auf „Abb. 2", obwohl nur eine Abbildung existiert; die Bilddatei liegt dem Auszug nicht bei (Inhalt nicht prüfbar). | Formalfehler mit Signalwirkung (Skriptbefund), zudem ist der Netzplan die einzige Visualisierung der Architektur und damit prüfungsrelevant (Präsentation: „Netzplan/Architektur als Grafik"). | Abbildungen durchnummerieren (Abb. 1 …), Bildunterschrift „Abbildung 1: Netzplan der WLAN-Authentifizierung" ergänzen, Textverweis anpassen, im Netzplan VLANs, IP-Bereiche und Serverrollen beschriften. |
| M2 | Kap. 4.1–4.2, Z. 35, 43–49 | NWA ohne Begründung der Gewichte, ohne genannte Bewertungsskala (0–10 nicht erläutert), ohne Begründung der Einzelwerte; „Integration AD" und „Know-how im Team" mischen Technik und Organisation; die Begründung, warum die bestehende PSK-Lösung nicht genügt, fehlt. | Eine nachvollziehbare Entscheidung braucht Kriterien, Gewichtung und Begründung (`schreibstil.md`, rote Faden Frage 4) – sonst bleibt die Entscheidung eine Behauptung. | Gewichtung je Kriterium begründen, Bewertungsskala angeben, je Kriterium einen Maßstab für die Punktvergabe formulieren, Begründung „warum PSK nicht genügt" ergänzen. |
| M3 | Kap. 1.2.1, Z. 17 | Die Zielkriterien sind nicht sauber formuliert: „Umstellung ohne Ausfall außerhalb eines Wartungsfensters" ist mehrdeutig; „keinen WLAN-Zugang mehr" verschmilzt Authentifizierung und Autorisierung. | RADIUS/802.1X authentifiziert, autorisiert wird über AD-Gruppen/VLAN – die Aussage suggeriert mehr, als die Lösung leistet; mehrdeutige Ziele sind später nicht abprüfbar. | Anforderungskatalog nach `templates/anforderungskatalog.md` mit Muss/Kann, Ausgangs- und Zielwert; Autorisierungsregel (z.B. AD-Gruppe je Rolle) explizit benennen. |
| M4 | Kap. 4.1, 5 (Z. 35, 53) | **Keine Versionsangaben**: Windows-Server-Edition/Build für NPS, Debian-Version der Vergleichs-VM, MDM-Produkt und Version, Access-Point-Modell/Firmware. | `techcheck.md` (Allgemein): ohne Version ist eine Konfiguration nicht nachvollziehbar und im Fachgespräch nicht verteidigbar. | Abschnitt „Testumgebung/Umgebung" als Tabelle ergänzen (System, Rolle, Version, Anzahl). |
| M5 | Kap. 5, Z. 53 | Der technische Kern der Umsetzung fehlt: beschrieben sind nur Zertifikatseinbindung und MDM-Verteilung; NPS-Richtlinie, EAP-Typ, Verschlüsselungsart (CCMP/AES), NAS-Typ, RADIUS-Shared-Secret je Access Point, Zertifikatstemplate und -laufzeit sowie die Verteilung des Stammzertifikats auf Windows (GPO/Autoupdate) fehlen. | L-111: Prozessschritte 3 Punkte, fachlicher Hintergrund 4 Punkte – das ist genau der Teil, den der Prüfling im Fachgespräch erklären muss. | Umsetzung in Konfigurationsschritte zerlegen (wer, welcher Schritt, welcher Befehl/Wert, wie wird die Wirkung geprüft, Beleg) und je Schritt einen Screenshot/Nachweis anhängen; Konfigurationen ins Anhangsheft. |
| M6 | Gesamtdokument | Es fehlt jede Sicherheitsbetrachtung: Schutzbedarf, DSGVO (AD-Konten und WLAN-Logs sind personenbezogene Daten, Aufbewahrung), Ausfallverhalten bei NPS-Ausfall (kein Fallback), Backup/Restore der NPS-Konfiguration, Monitoring der Authentifizierungsprotokolle, Adminzugriff/MFA, Zertifikatsrotation und -widerruf, Stärke und Trennung der RADIUS-Secrets je Access Point. | Das Projekt ist ein Sicherheitsprojekt – ohne Schutzniveau, Protokollierung und Restore-Nachweis bleibt die zentrale Wirkung unbelegt; `techcheck.md` fordert diese Punkte an dieser Stelle ausdrücklich. | Abschnitt „Sicherheitsbetrachtung" mit Schutzniveau, Risiken und Maßnahmen, Bezug auf BSI-IT-Grundschutz-Bausteine (z.B. CON.1 Netz, IND.2.1 Allgemeiner Server) mit Edition; keine Zertifizierungsbehauptung formulieren. |
| M7 | Kap. 2 (Z. 27) / fehlendes Kap. 7 | 3 h „Übergabe" sind geplant, ein Übergabe-/Abnahmeprotokoll, eine Schulung der Nutzer und die Betriebsübergabe existieren nicht. | Eine Abnahme ohne Protokoll ist in der IHK-Praxis ein Standardbeanstandungspunkt; die eingeplanten Stunden sind sonst nicht belegt. | Übergabeprotokoll nach `templates/uebergabeprotokoll.md` erstellen, Schulungs- und Kommunikationsplan ergänzen, Ergebnis in Kap. 7 dokumentieren. |
| M8 | Gesamtdokument | Abkürzungen werden nicht ausgeschrieben (PSK, MDM, EAP, RADIUS, 802.1X) und ein Abkürzungsverzeichnis fehlt. | `schreibstil.md`: Abkürzungen beim ersten Auftreten ausschreiben, Abkürzungsverzeichnis bei IHK-Doku; L-149 verlangt das Verzeichnis. | Erstnennung ausschreiben, Abkürzungsverzeichnis als eigener Abschnitt vor den Quellen ergänzen. |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| N1 | Kap. 4.1, Z. 39 | „Wie in Abb. 2 zu sehen, kommunizieren die Access Points über UDP 1812 mit dem NPS." – ungrammatischer Einschub; zudem fehlt der Hinweis, dass 1813 (Accounting) nicht beteiligt ist. | Sprachliche Unebenheit in einem Satz, der die zentrale Protokollaussage trägt. | „Wie in Abbildung 2 zu sehen ist, kommunizieren die Access Points über UDP 1812 (RADIUS-Authentifizierung) mit dem NPS." |
| N2 | Z. 21–29, Z. 43–49 | Beide Tabellen sind ohne Beschriftung (Skriptbefund). | Formalien und Lesbarkeit; Beschriftung gehört zur Tabellen-Logik der IHK-Doku. | „Tabelle 1: Phasen und Stundenplan", „Tabelle 2: Nutzwertanalyse" ergänzen und im Text referenzieren. |
| N3 | Z. 31, Z. 59 | Nummerierungssprünge 2 → 4 und 6 → 8; Kap. 1.2 besitzt nur ein Unterkapitel (1.2.1). | Gliederungsbruch, der auch die Querverweise im Dokument angreifbar macht. | Gliederung lückenlos nummerieren, 1.2/1.3 sinnvoll gliedern oder 1.2.1 zu 1.3 machen. |
| N4 | Z. 57 | Passiv und ohne Akteur/Datum: „Ein deaktiviertes Testkonto wurde abgewiesen." | Nachweisführung: Tests gehören mit Akteur, Datum und Ergebnisprotokoll dokumentiert (schreibstil: aktiv und mit Akteur). | „Am [[OFFEN: Datum]] habe ich mit dem Testkonto [[OFFEN: Konto]] unter Windows [[OFFEN: Version]] die Anmeldung am SSID [[OFFEN]] versucht; die Anmeldung wurde abgewiesen (NPS-Log, Ereignis-ID 6273, siehe Anlage A)." |

## Fehlende Belege

Offene Platzhalter im Dokument: **1** (`[[NACHWEIS: Screenshot MDM-Profil]]`, Z. 53) – laut `check_doc.py` ist damit kein abgabefertiger Stand erreicht. Hinzu kommen Aussagen ohne eigenen Marker, die ebenfalls einen Beleg brauchen:

| Fundstelle | Aussage | Benötigter Nachweis |
|---|---|---|
| Z. 9 | „60 Mitarbeitende", „48 Geräte", „seit 2021 nicht geändert" | Inventarliste/AP-Auszug, Änderungsnachweis des PSK |
| Z. 9 | Begründung „weil dafür alle 48 Geräte neu eingerichtet werden müssten" | Ist-Aufwand PSK-Rotation (ein Schlüsselwechsel ist ggf. ohne Neuaufbau möglich) – Begründung prüfen oder ersetzen |
| Z. 13 | Deaktivieren des AD-Kontos entzieht den WLAN-Zugang | Testprotokoll + NPS-Log (Z. 57, Anlage fehlt) |
| Z. 17 | drei messbare Kriterien | je Kriterium ein Testfall mit erwartetem Ergebnis und Nachweis |
| Z. 35 | „NPS war bereits lizenziert" | Lizenz-/Windows-Server-Edition-Nachweis; Rolle NPS in der Lizenz belegen |
| Z. 35 | „das Team kennt Windows-Server-Rollen" | Qualifikation der Beteiligten benennen (Abgrenzung Eigenleistung) |
| Z. 37 | Netzplan | Datei `bilder/netzplan.png` fehlt im Auszug; mit VLAN-/IP-Bereichen und Serverrollen nachreichen |
| Z. 43–49 | Gewichte und Punktwerte der NWA | Herleitung je Kriterium; Kostenzeile mit Kostengrundlage |
| Z. 49 | Nutzwert 5,9 (FreeRADIUS) | **Rechenfehler**, korrekt 6,1 |
| Z. 53 | „interne Zertifizierungsstelle" | Existenz und Name der CA, Template, Gültigkeit, Ausstellungsprozess belegen (bei 60 Mitarbeitenden untypisch – prüfen, ob eine CA existiert) |
| Z. 53 | MDM-Verteilung | Screenshot MDM-Profil (`[[NACHWEIS]]`), MDM-Produkt und Version |
| Z. 57 | Ereignis-ID 6273 | Logauszug als Anlage, Datum, Testkonto, Tester, erwartetes Ergebnis |
| Z. 61 | „41 statt 39 Stunden" | Projekttagebuch/Zeitnachweis; Abgleich mit dem genehmigten Antrag |

## Rückfragen an den Prüfling

Nur die Punkte, die die Bewertung verändern würden:

1. Ist die Datei der vollständige Abgabestand oder ein Auszug? (Formalien und Umfang bewertet 294 Wörter gegen 15–25 Seiten nach L-149 – V (soll))
2. Welche Stunden wurden im genehmigten Antrag beantragt und genehmigt, und wie werden die 41 h gegenüber dem Zeitnachweis vertreten?
3. Existiert die in Kap. 5 genannte interne Zertifizierungsstelle – wenn ja, welche (Produkt, Template, Gültigkeit, Ausstellungsweg)?
4. Ist WPA3-Enterprise tatsächlich das Ziel, oder ist WPA2-Enterprise gemeint – und ist EAP-TLS als WPA3-Stufe vorgesehen?
5. Liegen Kapitel 3 und 7, Kunden-/Administratordokumentation, Quellen- und Abkürzungsverzeichnis in einer anderen Fassung vor?
6. Welche Windows-Server-, Debian-, MDM- und Access-Point-Versionen wurden verwendet?
7. Wurde KI beim Schreiben oder Formulieren eingesetzt? (L-KI, Status V: Kennzeichnung mit Bezugsquelle und Verwendungsdatum an der jeweiligen Einsatzstelle sowie Eintrag im Literaturverzeichnis als „Hilfsmittel"; Werkzeug, Modell, Datum und Einsatzstelle sind von dir zu bestätigen)
8. Gibt es ein Projekttagebuch bzw. Nachweisblatt nach L-NW, aus dem die tatsächliche Stundenverteilung je Phase hervorgeht?

## Empfohlene nächste Schritte

1. **Stundenverstoß zuerst klären (K1):** Genehmigungsbescheid, Projekttagebuch und Zeitnachweis nebeneinanderlegen und die 41 h belastbar auflösen. Das ist der einzige Punkt, der eine formale Ablehnung auslösen kann – alle inhaltlichen Ergänzungen nützen nichts, solange die Zulassung offen ist.
2. **Kunden- und Administratordokumentation schreiben (K2):** höchster Punktwert je Stunde (10 Punkte laut L-111) und formell vorgeschrieben. Je Teil eigene Seitenzählung ab 1, Vorlagen `templates/kunden-dokumentation.md` und `templates/admin-dokumentation.md` verwenden, in den Anhang einbinden.
3. **Kernkapitel ergänzen und die Rechnung richtigstellen (H1, H3, H4, H6):** Kap. 3 (Ist-Analyse, Muss-/Kann-Anforderungen, Schnittstellen), Kap. 7 (Übergabe, Schulung, Abnahme inkl. Anlage), Wirtschaftlichkeit mit Kostengrundlage, Testmatrix mit Anforderungsbezug – und dabei die Nutzwertsumme auf 6,1 korrigieren sowie die Zielformulierung auf WPA2-Enterprise (802.1X) präzisieren oder EAP-TLS ergänzen.

## Bewertungsmaßstab

Skala 0–3 je Kriterium (3 = erfüllt, 2 = überwiegend erfüllt, 1 = teilweise erfüllt, 0 = nicht erfüllt). **Gesamtorientierung: 11 von 36 Punkten (30,6 %)** – 1 Fachlichkeit, 1 Struktur, 2 Praxisbezug, 2 Entscheidungen, 0 Wirtschaftlichkeit, 1 Sicherheit, 0 Dokumentation, 0 Quellen, 2 Sprache, 0 Formalien, 2 Eigenleistung, 0 Prüfungstauglichkeit. Keine Kriterien als „n. a." ausgewiesen.

Diese Prozentzahl ist eine Orientierung für die Priorisierung und **keine Notenprognose**; sie ersetzt weder die Bewertung durch den Prüfungsausschuss noch das Leipziger Punkteraster (Doku 60 Punkte: Ist-/Sollanalyse 10, Projektplanung 10, Projektdurchführung 10, Projektergebnisse 10, Kundendoku 10, Gestaltung 10). Nach dieser Priorisierung entfallen die größten Einzelverluste auf Kundendokumentation (10), Tests/Abnahme (6), Wirtschaftlichkeit (4) und Ist-/Sollanalyse/Schnittstellen (3 + 3) – die zuerst genannten Schritte decken genau diese Lücken. Die Bewertung der Formalien- und Umfangskriterien steht unter der in der Grundlage genannten Annahme, dass der geprüfte Auszug den vollständigen Abgabestand darstellt.
