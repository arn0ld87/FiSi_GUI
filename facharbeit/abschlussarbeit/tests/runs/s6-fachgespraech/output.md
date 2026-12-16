# Fachgespräch-Simulation (/fisi-fachgespraech)

Grundlage: Projektdoku "Netzsegmentierung mit VLANs und Firewall" (Art B, IHK-Projekt, Kunde Steuerkanzlei). Ich spiele den Prüfer, du antwortest. Rahmen laut Verordnung: Präsentation und Fachgespräch zusammen höchstens 30 Minuten, die Präsentation höchstens 15; fürs Fachgespräch sind mindestens 15 Minuten üblich (Empfehlung der DIHK). Bewertet werden Fachhintergrund sowie Argumentation, Begründung und Gesprächsführung. Ich stelle eine Frage pro Nachricht, gebe nach jeder Antwort höchstens einen Satz Kurz-Feedback und bohre bei schwachen Antworten nach. Die richtigen Antworten gibt es erst in der Auswertung.

---

**Prüfer – Frage 1 (projektbezogen):**
Ihr Projekt ist die Segmentierung des Kanzleinetzes. Warum genau dieses Projekt? Was war der Auslöser?

**Prüfling:**
Weil das Netz halt unsicher war und mein Chef das wollte.

**Prüfer:** Kurz-Feedback: "Unsicher" ist mir zu allgemein, und ein Auftrag allein ist noch keine fachliche Begründung.

---

**Prüfer – Frage 2 (wirtschaftlich, Entscheidung):**
Sie haben sich für OPNsense und gegen die kommerzielle Sophos XGS entschieden. Warum?

**Prüfling:**
Na weil der Chef nicht so viel Geld ausgeben wollte.

**Prüfer:** Kurz-Feedback: Das Kostenargument ist ein Anfang, aber ich vermisse Zahlen und die übrigen Entscheidungskriterien.

---

**Prüfer – Frage 3 (Sicherheit, technisch):**
Gäste und IoT-Geräte sollen das NAS mit den Mandantendaten nicht mehr erreichen. Wie haben Sie das technisch erreicht?

**Prüfling:**
VLANs trennen die Netze, dadurch ist es sicher.

**Prüfer – Nachfrage:**
Ein Gast-Client in VLAN 40 schickt ein Paket an das NAS, 10.10.20.10, Port 445. Wer entscheidet in Ihrem Aufbau, ob dieses Paket durchkommt, und wie?

**Prüfling:**
Hm, die Firewall lässt dann halt nichts durch.

**Prüfer:** Kurz-Feedback: Das bleibt mir zu pauschal; ich hätte gern gehört, welche Regel in Ihrem Regelwerk greift.

---

**Prüfer – Frage 4 (technisch):**
Ihr Regelwerk endet mit "Default deny". Was bedeutet das, und warum steht diese Regel unten?

**Prüfling:**
Default deny heißt, alles was nicht erlaubt ist, wird blockiert. Deshalb steht die Regel am Ende, weil die Regeln von oben nach unten abgearbeitet werden und die erste passende greift.

**Prüfer:** Kurz-Feedback: Das Prinzip haben Sie sauber erklärt; jetzt noch der Bezug zu Ihrem eigenen Regelwerk.

---

**Prüfer – Frage 5 (technisch, Infrastruktur):**
Ihre Gäste bekommen ihre Adressen automatisch. Wie läuft DHCP für das Gast-VLAN, und wo läuft der Dienst?

**Prüfling:**
DHCP macht der Router.

**Prüfer – Nachfrage:**
Eine DHCP-Anfrage ist ein Broadcast. Wie kommt sie über VLAN-Grenzen hinweg zum DHCP-Dienst?

**Prüfling:**
Weiß ich ehrlich gesagt nicht.

**Prüfer:** Kurz-Feedback: Danke für die ehrliche Antwort; das klären wir in der Auswertung.

---

**Prüfer – Frage 6 (Was wäre wenn / Sicherheit):**
Angenommen, ein Client im Client-VLAN 10 wird mit Ransomware infiziert, und der Client hat Zugriff auf das NAS mit den Mandantendaten. Was tun Sie?

**Prüfling:**
Ich würde das Backup zurückspielen.

**Prüfer:** Kurz-Feedback: Die Wiederherstellung gehört dazu, aber ich frage nach dem ganzen Vorgehen, und der Zeitpunkt des Zurückspielens ist ein anderer.

---

Damit sind wir am Ende der Simulation. Hier die Auswertung.

# Auswertung Fachgespräch-Simulation
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

| # | Frage (kurz) | Stufe | Was gut war | Was fehlte |
|---|---|---|---|---|
| 1 | Auslöser des Projekts | 1 – lückenhaft | Der Kern (Netz unsicher, Auftrag vom Betrieb) stimmt. | Keine konkrete Problembeschreibung: Gäste und IoT erreichen das NAS (Portscan im Ist-Protokoll, Anlage A1), keine Protokollierung, Schutzbedarf der Mandantendaten "hoch" (Vertraulichkeit). Kein Bezug zu Schutzzielen oder DSGVO. Keine eigene Rolle erkennbar. |
| 2 | Warum OPNsense statt Sophos XGS | 1 – lückenhaft | Das Kostenargument ist richtig und in der Doku angelegt (Einmalbudget ≤ 3.000 €). | Keine Zahlen (TCO über 3 Jahre: 1.290,00 € gegenüber 3.490,00 €, bei Sophos wegen 780,00 € jährlicher Lizenz). Die K.-o.-Kriterien (VLAN-Routing, Logging, Budget) fehlen. Es klingt wie die Entscheidung des Chefs, nicht wie eine eigene, begründete Auswahl. Die technische Eignung wird nicht erwähnt. |
| 3 | Wie erreichen Gäste das NAS nicht (inkl. Nachfrage Paket VLAN 40 → NAS:445) | 0 – nicht ausreichend | Immerhin wird die Firewall als Instanz genannt. | Die Hauptantwort ("VLANs trennen, dadurch sicher") widerspricht dem Kern der eigenen Doku: VLANs trennen nur auf Schicht 2; sobald dazwischen geroutet wird, ist die Trennung ohne Firewallregeln wirkungslos. Die entscheidende Regel 3 (VLAN 40 → RFC1918-Netze, verweigern + loggen) und der Negativtest T02 wurden nicht genannt. Nach der Nachfrage kam keine Substanz ("lässt halt nichts durch"). |
| 4 | Default deny, warum unten | 2 – solide | Definition korrekt; Reihenfolge von oben nach unten und "erste passende Regel greift" sind richtig begründet. | Kein Bezug zum eigenen Regelwerk (Regel 6, verweigern + loggen). Nicht gesagt, dass eine Allow-all-Regel oder eine Deny-Regel weiter oben alle folgenden verdecken würde. Stateful Inspection und Logging nicht erwähnt. |
| 5 | DHCP im Gast-VLAN, Dienst, Broadcast über VLANs (inkl. Nachfrage) | 0 – nicht ausreichend | Ehrlich zugegeben, dass die Antwort fehlt (gute Strategie, aber noch keine Lösung). | "Der Router" ist unscharf: Der Consumer-Router wurde durch die Firewall ersetzt, die jetzt Gateway je VLAN ist. Weder Dienst auf der Firewall je VLAN-Interface noch DHCP-Relay genannt; DORA-Ablauf und Broadcast-Problem unbekannt; keine Verbindung zu den Firewallregeln. |
| 6 | Ransomware auf Client in VLAN 10 | 1 – lückenhaft | Backup als Wiederherstellungsweg genannt. | Das Vorgehen vor dem Zurückspielen fehlt komplett: Eindämmung (Client vom Netz, Port sperren), Ausbreitung auf das NAS prüfen, Ursache klären, Zustand des Backups prüfen (nicht ebenfalls verschlüsselt, Offline- oder getrennt aufbewahrt), erst dann bereinigen und zurückspielen. Keine Aussage zu Dauer (RTO) oder zur DSGVO-Meldung, obwohl Mandantendaten betroffen sind. |

Gesamtbild nach Skala: 1, 1, 0, 2, 0, 1. Die Stärke ist das Grundprinzip der Firewall-Reihenfolge; die größten Risiken sind das Segmentierungsverständnis (Frage 3) und DHCP über VLANs (Frage 5), weil beide direkt in die Projektdoku gehören und ein Prüfer sie fast sicher aufgreift.

## Wissenslücken

**1. Segmentierung = VLAN plus Firewall.**
Ein VLAN trennt Broadcast-Domänen auf Schicht 2. Verkehr zwischen VLANs läuft nur über ein Gateway, hier die Firewall. Ob ein Paket passiert, entscheidet allein das Regelwerk. Für Gast-VLAN 40 → NAS 10.10.20.10:445 greift Regel 3: VLAN 40 → RFC1918-Netze, verweigern und loggen. Die Regel steht vor der Internetfreigabe (Regel 4), damit Gäste nur ins Internet kommen. Nachgewiesen wird das mit dem Negativtest T02 (Verbindung abgewiesen, Logeintrag Regel 3, Abb. 9 und 10). Lernempfehlung: eigene Doku, Tabelle 2 und T02 so üben, dass du den Weg eines Pakets Schritt für Schritt erzählen kannst; BSI IT-Grundschutz NET.1.1 (Netzarchitektur und -design) und NET.3.2 (Firewall).

**2. DHCP über VLAN-Grenzen.**
Die DHCP-Anfrage (DORA: Discover, Offer, Request, Acknowledge) ist am Anfang ein Broadcast und bleibt in seinem VLAN. Es gibt zwei übliche Lösungen. Entweder läuft der DHCP-Dienst direkt auf der Firewall, die in jedem VLAN ein Interface hat und je VLAN einen eigenen Adressbereich vergibt (Scope), oder ein DHCP-Relay leitet die Anfrage als Unicast an einen zentralen DHCP-Server weiter und trägt dabei die Relay-Adresse ein (giaddr), woran der Server den passenden Scope erkennt. Weil die Segmentierung auf Default deny steht, musst du außerdem wissen, wie DHCP-Verkehr am Interface erlaubt wird, und das ggf. im Test zeigen [[PRÜFEN: genaue Standardregeln von OPNsense für DHCP je Interface mit der eingesetzten Version]]. Lernempfehlung: RFC 2131 (DHCP) und RFC 3046 (Relay Agent), dazu die DHCP-Einstellungen der eingesetzten Firewall in der eigenen Doku nachlesen und dokumentieren.

**3. Wirtschaftliche Entscheidung mit Zahlen.**
Zur Entscheidung gehören die K.-o.-Kriterien (VLAN-Routing, Logging, Einmalbudget ≤ 3.000 €) und der Vergleich der Gesamtkosten über drei Jahre: OPNsense auf Appliance 1.290,00 €, Sophos XGS 3.490,00 € (1.150,00 € einmalig plus 3 × 780,00 € Lizenz). Ehrlich dazusagen: Eine monetäre Amortisation gibt es nicht, das Projekt senkt ein Risiko; der Nutzen ergibt sich aus Schutzbedarf und möglichen Folgen eines Datenabflusses. Lernempfehlung: `scripts/wirtschaftlichkeit.py tco` mit den eigenen Zahlen nachrechnen und die Rechnung auswendig erklären können.

**4. Ransomware-Vorfall: Reihenfolge.**
Erst eindämmen (betroffenen Client vom Netz nehmen, Zugriff auf das NAS und andere Freigaben prüfen), dann Umfang und Ursache klären, dann bereinigen (Client neu aufsetzen statt reparieren), prüfen, dass das Backup nicht mitverschlüsselt ist, und erst dann gezielt zurückspielen. Bei Mandantendaten kommt die Bewertung nach DSGVO dazu (Meldung an die Aufsichtsbehörde grundsätzlich innerhalb von 72 Stunden nach Bekanntwerden, Art. 33 DSGVO, bei einer Verletzung des Schutzes personenbezogener Daten). Zur Frage "wie lange dauert es" gehört eine realistische Zeitangabe aus dem eigenen Backup-Konzept (RTO/RPO). Lernempfehlung: BSI IT-Grundschutz DER.2.1 (Behandlung von Sicherheitsvorfällen) und CON.3 (Datensicherungskonzept); den Satz "Eindämmen, Analysieren, Bereinigen, Wiederherstellen" als Gerüst merken.

**5. Auslöser sauber begründen.**
Die Begründung lautet nicht "unsicher, Chef wollte", sondern: Ist-Zustand (flaches Netz 192.168.1.0/24, Gäste-WLAN im selben Netz), Nachweis (Portscan im Ist-Protokoll, A1), Schutzbedarf "hoch" für die Mandantendaten (Vertraulichkeit), keine Protokollierung. Dazu die eigene Rolle: Was hast du geplant, umgesetzt, getestet? Lernempfehlung: einen 30-Sekunden-Einstieg mit Problem, Ziel, Ergebnis vorbereiten.

## Widersprüche zur eigenen Dokumentation

- Antwort 3 ("VLANs trennen, dadurch sicher") widerspricht dem Kern der Doku, die ausdrücklich Firewallregeln zwischen den VLANs (Regel 3, Default deny) als Schutz ansetzt und per Negativtest T02 belegt.
- Antwort 3 (Nachfrage, "Firewall lässt halt nichts durch") passt nicht zum Regelwerk: Die Firewall lässt gewollt vieles durch (Regel 1 Clients → NAS SMB, Regel 4 Internet für Gäste). Entscheidend ist, welche Regel zuerst greift.
- Antwort 5 ("DHCP macht der Router") passt nicht zum Soll-Zustand: Der Consumer-Router ist durch die zentrale Firewall ersetzt, die als Gateway je VLAN dient. Die Aussage ist zudem unbestimmt, weil sie nicht sagt, auf welchem Gerät und je welchem VLAN der Dienst läuft.
- Antwort 2 nennt nur das Budget; die Doku begründet die Auswahl mit K.-o.-Kriterien und TCO. Wer in der Prüfung weniger sagt als seine Doku, wirkt, als habe er die Entscheidung nicht selbst getroffen.

## Tipps für das echte Gespräch

- Zugeben, wenn du etwas nicht weißt, und laut überlegen ("Broadcast bleibt im VLAN, also braucht es entweder einen Dienst im VLAN oder ein Relay"). Das ist besser als "weiß ich nicht" und Schweigen.
- Antworte immer mit Bezug zu deiner Doku: Tabelle, Regelnummer, Test-ID, Abbildung nennen.
- Bei Entscheidungen immer Kriterien und Zahlen nennen, nicht "weil der Chef das wollte".
- Nutze Fachbegriffe sauber (Schicht 2/3, Inter-VLAN-Routing, stateful, Scope, Relay).
- Spekuliere nicht über Themen, die nicht in deinem Projekt vorkamen.
- Beantworte "Was wäre wenn"-Fragen in Schritten (erst eindämmen, dann analysieren, dann wiederherstellen).

*Hinweis zur Simulation:* Wegen des vorgegebenen Antwortvorrats gab es sechs Hauptfragen statt der üblichen 8 bis 12 (Frage 2 zählt als wirtschaftliche Frage). Für Antworten auf weitere Fragen (z. B. IP-Plan /26 und /28, Management-VLAN, tagged/untagged, Datenschutz) lag nichts vor, deshalb wurden sie weggelassen. Ein echtes Gespräch deckt mehr ab; bereite diese Themen mit `templates/fachgespraech-fragenkatalog.md` vor.
