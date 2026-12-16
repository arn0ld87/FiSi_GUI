Probelauf mit frei erfundenem Projekt. Prüfe die technischen Aussagen der Dokumentation: 802.1X, EAP-TLS, RADIUS mit NPS, MAB, dynamische VLAN-Zuweisung, AD CS, Rechnungen und Testfälle. Nenne Fehler, Unschärfen und Stellen, an denen ein Prüfer nachhaken würde. Keine Rückfragen.
Bash: cd /Volumes/T7/Projekte/facharbeit/abschlussarbeit && ls && wc -l SKILL.md modes/techcheck.md; ls -la /Volumes/T7/Projekte/facharbeit/probelauf-8021x
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/SKILL.md
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/modes/techcheck.md
Bash: cat SKILL.md
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/SKILL.md
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/SKILL.md
Lese jetzt Projektakte und Referenzen, dann die Doku.
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektakte.md
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/references/techcheck.md
Bash: cd /Volumes/T7/Projekte/facharbeit && wc -l probelauf-8021x/*.md abschlussarbeit/references/{techcheck,wirtschaftlichkeit,zahlen-einheiten,qualitaetspruefung,di
Bash: cd /Volumes/T7/Projekte/facharbeit && wc -l probelauf-8021x/*.md abschlussarbeit/references/techcheck.md abschlussarbeit/references/wirtschaftlichkeit.md abschl
Bash: wc -l /Volumes/T7/Projekte/facharbeit/probelauf-8021x/*.md /Volumes/T7/Projekte/facharbeit/abschlussarbeit/references/techcheck.md /Volumes/T7/Projekte/facharbe
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/references/techcheck.md
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/references/techcheck.md
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/references/wirtschaftlichkeit.md
Read: /Volumes/T7/Projekte/facharbeit/abschlussarbeit/references/zahlen-einheiten.md
Referenzen gelesen, jetzt Schweregrade, Stundenrahmen, Diagramme, dann die Doku.
Grep: KRITISCH|HOCH|MITTEL|NIEDRIG
Grep: (?i)stunde|80 h|40 h
Grep: Diagramm gegen Text
Jetzt Projektakte und Doku lesen.
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektakte.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektakte.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Read: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.md
Doku komplett gelesen. Jetzt Rechnungen und NWA maschinell nachprüfen.
Bash: S=/Volumes/T7/Projekte/facharbeit/abschlussarbeit/scripts; D=/Volumes/T7/Projekte/facharbeit/probelauf-8021x; cat $D/anlagen/nutzwertanalyse.csv; echo ---; pyth
Bash: cat /Volumes/T7/Projekte/facharbeit/probelauf-8021x/anlagen/nutzwertanalyse.csv; echo ---; python3 /Volumes/T7/Projekte/facharbeit/abschlussarbeit/scripts/wirts
Bash: W=/Volumes/T7/Projekte/facharbeit/abschlussarbeit/scripts/wirtschaftlichkeit.py
python3 /Volumes/T7/Projekte/facharbeit/abschlussarbeit/scripts/wirtschaftlichke
Bash: python3 /Volumes/T7/Projekte/facharbeit/abschlussarbeit/scripts/wirtschaftlichkeit.py nwa /Volumes/T7/Projekte/facharbeit/probelauf-8021x/anlagen/nutzwertanalys
Bash: python3 /Volumes/T7/Projekte/facharbeit/abschlussarbeit/scripts/wirtschaftlichkeit.py amort --investition 1055 --einsparung 166.25 --laufend 47.50; echo "--- Ku
Edit: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektakte.md
Edit: /Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektakte.md
Techcheck nach `modes/techcheck.md`. Grundlage: die ganze `projektdokumentation.md`, `projektakte.md` und `anlagen/nutzwertanalyse.csv`. Gelesen habe ich auch `techcheck.md`, `wirtschaftlichkeit.md`, `zahlen-einheiten.md`, die Schweregrade aus `qualitaetspruefung.md`, die Diagramm-Prüfliste und den Stundenrahmen aus `ihk-anforderungen.md`. Art B (IHK-Projekt), Probelauf mit fiktiven Zahlen.

## Nachgerechnet (mit `wirtschaftlichkeit.py`)

| Rechnung | Doku | Ergebnis |
|---|---|---|
| Nutzwertanalyse | 7,55 / 5,95 / 6,05 | stimmt |
| Gewichte um 10 Prozentpunkte verschoben (5 %/20 %) | 7,15 / 6,55 / 6,55 | stimmt (von Hand gerechnet) |
| Projektkosten | 1.055,00 € | stimmt |
| Amortisation, so gerechnet wie in der Doku | 8,88 Monate, nach Monat 9 bei +13,75 € | stimmt |
| Amortisation aus Kundensicht (45 h × 95 € + 180 €) | – | **37,52 Monate**. Annahme: auch die Stunden des Prüflings gehen mit 95 €/h in die Rechnung an den Kunden |
| Stundensummen geplant und tatsächlich | je 40 h | stimmt, liegt im Rahmen von 40 h (V) |
| Anteil Plagwitz | ⅓ = 1,75 h | 38/121 sind 31 %, das wären 1,65 h; 5/14 Switches sind 36 % |

Abbildung 1 (Netzplan) fehlt. Die Prüfliste „Diagramm gegen Text“ ließ sich deshalb nicht anwenden.

## Befunde

| Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere |
|---|---|---|---|---|---|
| 1 | 6.2 T5, 8.1 | Telefon ohne LLDP-MED „erfuhr das Voice-VLAN nicht und landete deshalb im Gäste-VLAN“ | falsch | LLDP-MED sagt dem Telefon nur, mit welchem VLAN-Tag es senden soll. Auf die Authentifizierung hat es keinen Einfluss. Ins Gäste-VLAN kommt ein Gerät, wenn MAB fehlschlägt (MAC nicht in der Liste) oder wenn ungetaggter Verkehr in der Daten-Domäne nicht authentifiziert ist. Ursache mit NPS-Ereignis und Switch-Log belegen. Diese Begründung greift ein Prüfer sofort an. | HOCH |
| 2 | 6.2 T5, 8.1 | Telefon statisch konfiguriert, „damit vom dynamischen Verfahren ausgenommen“ | ungenau | Statisch ist nur das VLAN-Tag am Telefon. Die Zulassung läuft weiter über MAB. Genau benennen, was statisch ist. | MITTEL |
| 3 | 4.3 Tab. 10, 5.4 | Telefone „MAB, Voice-VLAN → 30“ | unvollständig | Zum Voice-VLAN genügt Tunnel-Private-Group-ID meist nicht. Der Switch braucht ein herstellerspezifisches Attribut, bei Cisco zum Beispiel `cisco-av-pair = device-traffic-class=voice`, und einen Host-Modus wie Multi-Domain. Annahme, denn der Hersteller ist offen. Außerdem fehlt: Hängen Notebooks hinter den Telefonen? Dann sind zwei Domänen pro Port zu konfigurieren und zu testen. | HOCH |
| 4 | 4.3 MAB, Akte E4 | „gepflegte Geräteliste“ in NPS | nicht umgesetzt beschrieben (der Marker in der Doku stimmt fachlich) | NPS hat keine eigene MAC-Liste. Üblich sind AD-Konten mit der MAC als Name und Kennwort, oder der Registrierungswert „User Identity Attribute“ = 31 (Calling-Station-ID). Folgen: In der Richtlinie muss PAP („unverschlüsselte Authentifizierung“) erlaubt sein, und die Kennwortrichtlinie im AD kollidiert mit der MAC als Kennwort. Von dieser Lösung hängt A2 ab. | HOCH |
| 5 | 5.1 | Einstufige Enterprise CA | Architektur-Lücke | Es fehlt, dass NPS beim EAP-TLS standardmäßig die Sperrliste prüft. Ist die CRL abgelaufen oder der Sperrlisten-Verteilungspunkt (CDP) nicht erreichbar, schlagen **alle** Anmeldungen fehl. Die einzige CA wird so zum Single Point of Failure. CDP (LDAP/HTTP), Gültigkeit der CRL und Überlappung nennen. | HOCH |
| 6 | 5.1 | Zertifikatvorlage für Computer | unvollständig | Fehlt: Basisvorlage, EKU Client Authentication, Berechtigungen „Registrieren/Automatisch registrieren“ nur für Domänencomputer, Gültigkeit und Verlängerung. Für das NPS-Zertifikat Server Authentication (z. B. Vorlage „RAS- und IAS-Server“). Zu großzügige Vorlagenrechte sind ein bekannter AD-CS-Angriffsweg. | MITTEL |
| 7 | 4.3 Tab. 10, 5.4 | Fehlgeschlagene Anmeldung → VLAN 40 | Folgen fehlen | Ein Notebook mit abgelaufenem oder fehlendem Zertifikat landet in VLAN 40 und erreicht dort weder CA noch DC. Verlängern ist dann unmöglich, das Gerät ist ausgesperrt. Ebenso offen: Wie kommt ein **neues** Notebook an sein erstes Zertifikat (Bereitstellung)? | MITTEL |
| 8 | 5.3 | Authentifizierungsmodus offen | technisch entscheidend | Mit „Benutzer- oder Computerauthentifizierung“ versucht Windows nach der Anmeldung eine Benutzerauthentifizierung. Ohne Benutzerzertifikat scheitert sie, und das Notebook landet in VLAN 40. Bei reinen Computerzertifikaten ist „Computerauthentifizierung“ zu wählen. Dass der Dienst Wired AutoConfig (dot3svc) auf automatischen Start gestellt wird, ist richtig und wichtig, weil er standardmäßig manuell startet. | MITTEL |
| 9 | 4.2 Verfahren | PEAP verworfen, weil „A1 verlangt Anmeldung ohne Benutzereingriff“ | ungenau | PEAP-MSCHAPv2 schafft das ebenfalls, mit dem Kennwort des Computerkontos. Tragfähig sind andere Gründe: MSCHAPv2 ist kryptografisch schwach, ohne erzwungene Prüfung des Serverzertifikats lassen sich Zugangsdaten über einen Fake-Authenticator abgreifen, und Credential Guard blockiert das MSCHAPv2-SSO (`techcheck.md`). | MITTEL |
| 10 | 4.2 | Credential Guard „unter Windows 11“ | unscharf | Version und Edition nennen. Ab 22H2 ist Credential Guard auf geeigneten, domänengebundenen Enterprise- und Education-Geräten standardmäßig aktiv. Annahme aus Kenntnis, Microsoft-Doku dazu nicht live geprüft. Der Marker ist berechtigt. | NIEDRIG |
| 11 | 4.3 Gäste-VLAN, 5.5 | „keine Route in die internen Netze“ und „Regeln … nur Internet“ | widersprüchlich/unklar | Routing und Filterung sind zwei Dinge. Entscheidend ist, ob die Core-Switches zwischen den VLANs routen (SVIs). Dann ist die Firewall nicht der einzige Weg. Offen ist auch, wer in VLAN 40 DHCP und DNS liefert: Liegt DHCP auf dem DC, braucht es eine Relay-Freigabe zum DC, und das widerspricht „kein Zugriff“. | HOCH |
| 12 | 1.1, 4.3 | NPS auf den beiden DCs | Architekturfrage | Wo stehen die DCs? Liegen sie im Zentrum, hängt jede Anmeldung in Plagwitz am IPsec-Tunnel. Fällt der Tunnel aus, scheitern alle Anmeldungen am Standort. Zusammen mit dem offenen Critical-VLAN (Marker in 4.3) ist das der wahrscheinlichste Totalausfall. Nebenbei: Switches sprechen damit direkt mit Tier-0-Systemen. | HOCH |
| 13 | 4.3 Tab. 10 | Konferenzraumsysteme im Drucker-VLAN | schwach begründet | Gemeinsames VLAN für unterschiedliche Geräteklassen. Konferenzsysteme brauchen oft Internet- oder Cloud-Zugang. Wer eine MAC fälscht, erreicht alles, was Drucker erreichen. Der Marker zu Scans nach VLAN 10 ist richtig. | MITTEL |
| 14 | 5.4, 6.2 T8 | MAB als Rückfall, Anmeldedauer 4,2 s | ungeprüft | Herstellerabhängig: Ohne angepasste Timer fällt der Switch erst nach den 802.1X-Timeouts auf MAB zurück, bei Cisco im Standard rund 90 s. T8 misst offenbar nur Notebooks. Werte für MAB-Geräte und für den Fall „unbekannt → VLAN 40“ fehlen, ebenso Reihenfolge und Priorität von dot1x und MAB. | MITTEL |
| 15 | 4.3 | Wird ein Zertifikat gesperrt, wirkt das wann? | fehlt | Kein Change of Authorization (CoA) und keine Reauthentifizierung genannt. Ein gesperrtes Gerät bleibt bis zum nächsten Link-Down am Netz. | NIEDRIG |
| 16 | 6.1/6.2 | Testkonzept | Negativtests fehlen | Fehlen: gesperrtes bzw. abgelaufenes Zertifikat, Notebook mit gefälschter Drucker-MAC (Was erreicht es aus VLAN 20?), beide NPS ausgefallen, DHCP und DNS sowie Internet in VLAN 40, PC hinter Telefon. T3 prüft nur Ping und SMB. Ergänzen: RDP, LDAP/DNS zum DC, Weboberflächen der Drucker, Management von Switches und Firewall. | HOCH |
| 17 | 6.2 T6 | „erfüllt“, Umschaltung nach 12 s | kein Maßstab | Für T6 gibt es kein Soll. 12 s liegen über dem eigenen Kriterium von 10 s aus T8. Erklären, wovon die Zeit abhängt (RADIUS-Timeout, Wiederholungen, Dead-Time am Switch), und wie der Ausfall erzeugt wurde. | MITTEL |
| 18 | 6.2 T7, A4 | Rückbau „je Switch < 15 min“ | Nachweis teilweise | Gemessen an 1 von 5 Switches. In der Doku ehrlich benannt. A4 als „erfüllt“ nur mit dieser Einschränkung. | MITTEL |
| 19 | 8.1 Zielerreichung | „Fremdgeräte erhalten nur noch das Gäste-VLAN“ | überzogen | Gilt nicht für ein Gerät mit gefälschter MAB-MAC (VLAN 20) und nicht für ausgenommene Ports (5.4 Schritt 4). A2 ist zu 11 von 14 erfüllt. Einschränken. | MITTEL |
| 20 | 3.2.2 | Investition mit internen Sätzen, Einsparung mit 95 €/h | Sichten gemischt (Marker vorhanden) | Aus Kundensicht 37,52 statt 8,88 Monate. Eine Sicht festlegen und durchziehen. | HOCH |
| 21 | 3.2.1 vs. 1.4/5.4/6.1 | „Zwei Samstagseinsätze“ 180 € | widersprüchlich | Genutzt wurden drei Wartungsfenster (06.03., 13.03., Tests 20.03.). Kostenposten anpassen oder erklären. | MITTEL |
| 22 | 3.2.2 | Portpflege „entfällt“, neu 0,5 h | Plausibilität | Für 14 MAB-Geräte bleibt die MAC-Pflege. Gerätetausch bei Druckern und Telefonen erzeugt weiter Tickets. Die 0,5 h begründen, zum Beispiel mit erwarteten Vorgängen pro Monat. | MITTEL |
| 23 | 3.1 | Anteil ⅓, begründet mit 31 % und 5/14 | unscharf | Die beiden Bezugsgrößen geben 31 % und 36 %, gerechnet wird mit 33 %. Eine Basis wählen und mit ihr rechnen. | NIEDRIG |
| 24 | 4.2 | Kriterium „Kosten“ in der NWA plus eigene Kostenrechnung | doppelt gewertet | Warnsignal laut `wirtschaftlichkeit.py`-Referenz. Begründen oder aus der NWA nehmen. Unabhängig davon lag die RADIUS-Entscheidung zeitlich vor der für EAP-TLS. Mit EAP-TLS verliert „AD-Integration“ an Gewicht (25 %), weil FreeRADIUS Zertifikate auch ohne winbind prüft. | NIEDRIG |
| 25 | 4.3 Ausfallsicherheit | Richtlinien auf beiden NPS „identisch“ | ohne Verfahren | Nennen, wie abgeglichen wird, zum Beispiel `netsh nps export/import` bzw. `Export-NpsConfiguration`. Ohne Abgleich laufen die Server auseinander. | MITTEL |
| 26 | 3.1 | Verweis „Tabelle 4b“ | falsch | Gemeint ist Tabelle 5. | NIEDRIG |
| 27 | 8.1 Tab. 13 | Ist „Puffer 1 h“ | unscharf | Puffer ist keine Tätigkeit. Tatsächliche Stunden der Tätigkeit zuordnen oder 39 h ausweisen (Marker vorhanden). | NIEDRIG |
| 28 | 4.3 | RFC 3580, Attribute Tunnel-Type/-Medium-Type/-Private-Group-ID | korrekt | Werte nennen: Tunnel-Type = 13 (VLAN), Tunnel-Medium-Type = 6 (802). Die Abschnittsnummer 3.31 habe ich nicht online gegengeprüft. | – |
| 29 | 4.1, 4.3, 5.2, 5.3 | 802.1X-2020-Rollen, RFC 5216, NPS-Registrierung im AD, PacketFence nutzt FreeRADIUS, Wired AutoConfig | korrekt | Nur die Quellenmarker auflösen. | – |
| 30 | 5.1 | AD CS auf DC, Begründung zur einstufigen PKI | Marker berechtigt | Liegt die CA auf einem DC: tragfähig begründen oder umplanen. | MITTEL |

## Wo ein Prüfer nachhaken würde (Auswahl)

- „Warum genau landete das Telefon im Gäste-VLAN?“ (Nr. 1)
- „Was passiert in Plagwitz, wenn der IPsec-Tunnel oder die CRL ausfällt?“ (Nr. 5, 12)
- „Zeigen Sie, wie Ihre MAB-Liste in NPS technisch aussieht.“ (Nr. 4)
- „Ich stecke mein Notebook mit der MAC Ihres Druckers ein. Was erreiche ich?“ (Nr. 13, 16)
- „Aus wessen Sicht rechnen Sie die Amortisation?“ (Nr. 20)
- „Wie kommt ein neues Notebook zu seinem ersten Zertifikat?“ (Nr. 7)

## Was offen bleibt

- Die Projektakte habe ich **nicht** fortgeschrieben, weil die Schreibberechtigung abgelehnt wurde. Vorgesehen war: eine Zeile im KI-Einsatz (09.12.2026, `/fisi-techcheck`, nur Prüfung) und als offene Punkte Nr. 1, 3, 4, 5, 11/12, 16, 20 und 21 aus der Tabelle. Gibst du die Berechtigung frei, trage ich sie nach.
- Herstellerabhängige Punkte (Nr. 3, 14) bleiben Annahme, bis Hersteller, Modell und Firmware der Switches feststehen. Die Microsoft-Fakten (Nr. 4, 9, 10) stammen aus Kenntnis und wurden nicht live gegen Microsoft Learn geprüft.
- Nächster Schritt: Nr. 1, 4 und 12 klären. Davon hängen A2 und die Ausfallbetrachtung ab, danach `/fisi-redteam`.

## Verbesserungsideen am Skill

- `wirtschaftlichkeit.py amort` lehnt `--einsparung 166,25` mit „invalid float value“ ab. Laut Hilfetext sind Zahlen mit Dezimalkomma erlaubt. `amort` (wahrscheinlich auch `strom` und `tco`) sollte denselben Zahlenparser nutzen wie `kosten` und `nwa`.
Techcheck nach `modes/techcheck.md`. Grundlage: die ganze `projektdokumentation.md`, `projektakte.md` und `anlagen/nutzwertanalyse.csv`. Gelesen habe ich auch `techcheck.md`, `wirtschaftlichkeit.md`, `zahlen-einheiten.md`, die Schweregrade aus `qualitaetspruefung.md`, die Diagramm-Prüfliste und den Stundenrahmen aus `ihk-anforderungen.md`. Art B (IHK-Projekt), Probelauf mit fiktiven Zahlen.

## Nachgerechnet (mit `wirtschaftlichkeit.py`)

| Rechnung | Doku | Ergebnis |
|---|---|---|
| Nutzwertanalyse | 7,55 / 5,95 / 6,05 | stimmt |
| Gewichte um 10 Prozentpunkte verschoben (5 %/20 %) | 7,15 / 6,55 / 6,55 | stimmt (von Hand gerechnet) |
| Projektkosten | 1.055,00 € | stimmt |
| Amortisation, so gerechnet wie in der Doku | 8,88 Monate, nach Monat 9 bei +13,75 € | stimmt |
| Amortisation aus Kundensicht (45 h × 95 € + 180 €) | – | **37,52 Monate**. Annahme: auch die Stunden des Prüflings gehen mit 95 €/h in die Rechnung an den Kunden |
| Stundensummen geplant und tatsächlich | je 40 h | stimmt, liegt im Rahmen von 40 h (V) |
| Anteil Plagwitz | ⅓ = 1,75 h | 38/121 sind 31 %, das wären 1,65 h; 5/14 Switches sind 36 % |

Abbildung 1 (Netzplan) fehlt. Die Prüfliste „Diagramm gegen Text“ ließ sich deshalb nicht anwenden.

## Befunde

| Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere |
|---|---|---|---|---|---|
| 1 | 6.2 T5, 8.1 | Telefon ohne LLDP-MED „erfuhr das Voice-VLAN nicht und landete deshalb im Gäste-VLAN“ | falsch | LLDP-MED sagt dem Telefon nur, mit welchem VLAN-Tag es senden soll. Auf die Authentifizierung hat es keinen Einfluss. Ins Gäste-VLAN kommt ein Gerät, wenn MAB fehlschlägt (MAC nicht in der Liste) oder wenn ungetaggter Verkehr in der Daten-Domäne nicht authentifiziert ist. Ursache mit NPS-Ereignis und Switch-Log belegen. Diese Begründung greift ein Prüfer sofort an. | HOCH |
| 2 | 6.2 T5, 8.1 | Telefon statisch konfiguriert, „damit vom dynamischen Verfahren ausgenommen“ | ungenau | Statisch ist nur das VLAN-Tag am Telefon. Die Zulassung läuft weiter über MAB. Genau benennen, was statisch ist. | MITTEL |
| 3 | 4.3 Tab. 10, 5.4 | Telefone „MAB, Voice-VLAN → 30“ | unvollständig | Zum Voice-VLAN genügt Tunnel-Private-Group-ID meist nicht. Der Switch braucht ein herstellerspezifisches Attribut, bei Cisco zum Beispiel `cisco-av-pair = device-traffic-class=voice`, und einen Host-Modus wie Multi-Domain. Annahme, denn der Hersteller ist offen. Außerdem fehlt: Hängen Notebooks hinter den Telefonen? Dann sind zwei Domänen pro Port zu konfigurieren und zu testen. | HOCH |
| 4 | 4.3 MAB, Akte E4 | „gepflegte Geräteliste“ in NPS | nicht umgesetzt beschrieben (der Marker in der Doku stimmt fachlich) | NPS hat keine eigene MAC-Liste. Üblich sind AD-Konten mit der MAC als Name und Kennwort, oder der Registrierungswert „User Identity Attribute“ = 31 (Calling-Station-ID). Folgen: In der Richtlinie muss PAP („unverschlüsselte Authentifizierung“) erlaubt sein, und die Kennwortrichtlinie im AD kollidiert mit der MAC als Kennwort. Von dieser Lösung hängt A2 ab. | HOCH |
| 5 | 5.1 | Einstufige Enterprise CA | Architektur-Lücke | Es fehlt, dass NPS beim EAP-TLS standardmäßig die Sperrliste prüft. Ist die CRL abgelaufen oder der Sperrlisten-Verteilungspunkt (CDP) nicht erreichbar, schlagen **alle** Anmeldungen fehl. Die einzige CA wird so zum Single Point of Failure. CDP (LDAP/HTTP), Gültigkeit der CRL und Überlappung nennen. | HOCH |
| 6 | 5.1 | Zertifikatvorlage für Computer | unvollständig | Fehlt: Basisvorlage, EKU Client Authentication, Berechtigungen „Registrieren/Automatisch registrieren“ nur für Domänencomputer, Gültigkeit und Verlängerung. Für das NPS-Zertifikat Server Authentication (z. B. Vorlage „RAS- und IAS-Server“). Zu großzügige Vorlagenrechte sind ein bekannter AD-CS-Angriffsweg. | MITTEL |
| 7 | 4.3 Tab. 10, 5.4 | Fehlgeschlagene Anmeldung → VLAN 40 | Folgen fehlen | Ein Notebook mit abgelaufenem oder fehlendem Zertifikat landet in VLAN 40 und erreicht dort weder CA noch DC. Verlängern ist dann unmöglich, das Gerät ist ausgesperrt. Ebenso offen: Wie kommt ein **neues** Notebook an sein erstes Zertifikat (Bereitstellung)? | MITTEL |
| 8 | 5.3 | Authentifizierungsmodus offen | technisch entscheidend | Mit „Benutzer- oder Computerauthentifizierung“ versucht Windows nach der Anmeldung eine Benutzerauthentifizierung. Ohne Benutzerzertifikat scheitert sie, und das Notebook landet in VLAN 40. Bei reinen Computerzertifikaten ist „Computerauthentifizierung“ zu wählen. Dass der Dienst Wired AutoConfig (dot3svc) auf automatischen Start gestellt wird, ist richtig und wichtig, weil er standardmäßig manuell startet. | MITTEL |
| 9 | 4.2 Verfahren | PEAP verworfen, weil „A1 verlangt Anmeldung ohne Benutzereingriff“ | ungenau | PEAP-MSCHAPv2 schafft das ebenfalls, mit dem Kennwort des Computerkontos. Tragfähig sind andere Gründe: MSCHAPv2 ist kryptografisch schwach, ohne erzwungene Prüfung des Serverzertifikats lassen sich Zugangsdaten über einen Fake-Authenticator abgreifen, und Credential Guard blockiert das MSCHAPv2-SSO (`techcheck.md`). | MITTEL |
| 10 | 4.2 | Credential Guard „unter Windows 11“ | unscharf | Version und Edition nennen. Ab 22H2 ist Credential Guard auf geeigneten, domänengebundenen Enterprise- und Education-Geräten standardmäßig aktiv. Annahme aus Kenntnis, Microsoft-Doku dazu nicht live geprüft. Der Marker ist berechtigt. | NIEDRIG |
| 11 | 4.3 Gäste-VLAN, 5.5 | „keine Route in die internen Netze“ und „Regeln … nur Internet“ | widersprüchlich/unklar | Routing und Filterung sind zwei Dinge. Entscheidend ist, ob die Core-Switches zwischen den VLANs routen (SVIs). Dann ist die Firewall nicht der einzige Weg. Offen ist auch, wer in VLAN 40 DHCP und DNS liefert: Liegt DHCP auf dem DC, braucht es eine Relay-Freigabe zum DC, und das widerspricht „kein Zugriff“. | HOCH |
| 12 | 1.1, 4.3 | NPS auf den beiden DCs | Architekturfrage | Wo stehen die DCs? Liegen sie im Zentrum, hängt jede Anmeldung in Plagwitz am IPsec-Tunnel. Fällt der Tunnel aus, scheitern alle Anmeldungen am Standort. Zusammen mit dem offenen Critical-VLAN (Marker in 4.3) ist das der wahrscheinlichste Totalausfall. Nebenbei: Switches sprechen damit direkt mit Tier-0-Systemen. | HOCH |
| 13 | 4.3 Tab. 10 | Konferenzraumsysteme im Drucker-VLAN | schwach begründet | Gemeinsames VLAN für unterschiedliche Geräteklassen. Konferenzsysteme brauchen oft Internet- oder Cloud-Zugang. Wer eine MAC fälscht, erreicht alles, was Drucker erreichen. Der Marker zu Scans nach VLAN 10 ist richtig. | MITTEL |
| 14 | 5.4, 6.2 T8 | MAB als Rückfall, Anmeldedauer 4,2 s | ungeprüft | Herstellerabhängig: Ohne angepasste Timer fällt der Switch erst nach den 802.1X-Timeouts auf MAB zurück, bei Cisco im Standard rund 90 s. T8 misst offenbar nur Notebooks. Werte für MAB-Geräte und für den Fall „unbekannt → VLAN 40“ fehlen, ebenso Reihenfolge und Priorität von dot1x und MAB. | MITTEL |
| 15 | 4.3 | Wird ein Zertifikat gesperrt, wirkt das wann? | fehlt | Kein Change of Authorization (CoA) und keine Reauthentifizierung genannt. Ein gesperrtes Gerät bleibt bis zum nächsten Link-Down am Netz. | NIEDRIG |
| 16 | 6.1/6.2 | Testkonzept | Negativtests fehlen | Fehlen: gesperrtes bzw. abgelaufenes Zertifikat, Notebook mit gefälschter Drucker-MAC (Was erreicht es aus VLAN 20?), beide NPS ausgefallen, DHCP und DNS sowie Internet in VLAN 40, PC hinter Telefon. T3 prüft nur Ping und SMB. Ergänzen: RDP, LDAP/DNS zum DC, Weboberflächen der Drucker, Management von Switches und Firewall. | HOCH |
| 17 | 6.2 T6 | „erfüllt“, Umschaltung nach 12 s | kein Maßstab | Für T6 gibt es kein Soll. 12 s liegen über dem eigenen Kriterium von 10 s aus T8. Erklären, wovon die Zeit abhängt (RADIUS-Timeout, Wiederholungen, Dead-Time am Switch), und wie der Ausfall erzeugt wurde. | MITTEL |
| 18 | 6.2 T7, A4 | Rückbau „je Switch < 15 min“ | Nachweis teilweise | Gemessen an 1 von 5 Switches. In der Doku ehrlich benannt. A4 als „erfüllt“ nur mit dieser Einschränkung. | MITTEL |
| 19 | 8.1 Zielerreichung | „Fremdgeräte erhalten nur noch das Gäste-VLAN“ | überzogen | Gilt nicht für ein Gerät mit gefälschter MAB-MAC (VLAN 20) und nicht für ausgenommene Ports (5.4 Schritt 4). A2 ist zu 11 von 14 erfüllt. Einschränken. | MITTEL |
| 20 | 3.2.2 | Investition mit internen Sätzen, Einsparung mit 95 €/h | Sichten gemischt (Marker vorhanden) | Aus Kundensicht 37,52 statt 8,88 Monate. Eine Sicht festlegen und durchziehen. | HOCH |
| 21 | 3.2.1 vs. 1.4/5.4/6.1 | „Zwei Samstagseinsätze“ 180 € | widersprüchlich | Genutzt wurden drei Wartungsfenster (06.03., 13.03., Tests 20.03.). Kostenposten anpassen oder erklären. | MITTEL |
| 22 | 3.2.2 | Portpflege „entfällt“, neu 0,5 h | Plausibilität | Für 14 MAB-Geräte bleibt die MAC-Pflege. Gerätetausch bei Druckern und Telefonen erzeugt weiter Tickets. Die 0,5 h begründen, zum Beispiel mit erwarteten Vorgängen pro Monat. | MITTEL |
| 23 | 3.1 | Anteil ⅓, begründet mit 31 % und 5/14 | unscharf | Die beiden Bezugsgrößen geben 31 % und 36 %, gerechnet wird mit 33 %. Eine Basis wählen und mit ihr rechnen. | NIEDRIG |
| 24 | 4.2 | Kriterium „Kosten“ in der NWA plus eigene Kostenrechnung | doppelt gewertet | Warnsignal laut `wirtschaftlichkeit.py`-Referenz. Begründen oder aus der NWA nehmen. Unabhängig davon lag die RADIUS-Entscheidung zeitlich vor der für EAP-TLS. Mit EAP-TLS verliert „AD-Integration“ an Gewicht (25 %), weil FreeRADIUS Zertifikate auch ohne winbind prüft. | NIEDRIG |
| 25 | 4.3 Ausfallsicherheit | Richtlinien auf beiden NPS „identisch“ | ohne Verfahren | Nennen, wie abgeglichen wird, zum Beispiel `netsh nps export/import` bzw. `Export-NpsConfiguration`. Ohne Abgleich laufen die Server auseinander. | MITTEL |
| 26 | 3.1 | Verweis „Tabelle 4b“ | falsch | Gemeint ist Tabelle 5. | NIEDRIG |
| 27 | 8.1 Tab. 13 | Ist „Puffer 1 h“ | unscharf | Puffer ist keine Tätigkeit. Tatsächliche Stunden der Tätigkeit zuordnen oder 39 h ausweisen (Marker vorhanden). | NIEDRIG |
| 28 | 4.3 | RFC 3580, Attribute Tunnel-Type/-Medium-Type/-Private-Group-ID | korrekt | Werte nennen: Tunnel-Type = 13 (VLAN), Tunnel-Medium-Type = 6 (802). Die Abschnittsnummer 3.31 habe ich nicht online gegengeprüft. | – |
| 29 | 4.1, 4.3, 5.2, 5.3 | 802.1X-2020-Rollen, RFC 5216, NPS-Registrierung im AD, PacketFence nutzt FreeRADIUS, Wired AutoConfig | korrekt | Nur die Quellenmarker auflösen. | – |
| 30 | 5.1 | AD CS auf DC, Begründung zur einstufigen PKI | Marker berechtigt | Liegt die CA auf einem DC: tragfähig begründen oder umplanen. | MITTEL |

## Wo ein Prüfer nachhaken würde (Auswahl)

- „Warum genau landete das Telefon im Gäste-VLAN?“ (Nr. 1)
- „Was passiert in Plagwitz, wenn der IPsec-Tunnel oder die CRL ausfällt?“ (Nr. 5, 12)
- „Zeigen Sie, wie Ihre MAB-Liste in NPS technisch aussieht.“ (Nr. 4)
- „Ich stecke mein Notebook mit der MAC Ihres Druckers ein. Was erreiche ich?“ (Nr. 13, 16)
- „Aus wessen Sicht rechnen Sie die Amortisation?“ (Nr. 20)
- „Wie kommt ein neues Notebook zu seinem ersten Zertifikat?“ (Nr. 7)

## Was offen bleibt

- Die Projektakte habe ich **nicht** fortgeschrieben, weil die Schreibberechtigung abgelehnt wurde. Vorgesehen war: eine Zeile im KI-Einsatz (09.12.2026, `/fisi-techcheck`, nur Prüfung) und als offene Punkte Nr. 1, 3, 4, 5, 11/12, 16, 20 und 21 aus der Tabelle. Gibst du die Berechtigung frei, trage ich sie nach.
- Herstellerabhängige Punkte (Nr. 3, 14) bleiben Annahme, bis Hersteller, Modell und Firmware der Switches feststehen. Die Microsoft-Fakten (Nr. 4, 9, 10) stammen aus Kenntnis und wurden nicht live gegen Microsoft Learn geprüft.
- Nächster Schritt: Nr. 1, 4 und 12 klären. Davon hängen A2 und die Ausfallbetrachtung ab, danach `/fisi-redteam`.

## Verbesserungsideen am Skill

- `wirtschaftlichkeit.py amort` lehnt `--einsparung 166,25` mit „invalid float value“ ab. Laut Hilfetext sind Zahlen mit Dezimalkomma erlaubt. `amort` (wahrscheinlich auch `strom` und `tco`) sollte denselben Zahlenparser nutzen wie `kosten` und `nwa`.