# Testlauf s6: /fisi-fachgespraech (Netzsegmentierung)

Testaufbau: Das Gespräch ist simuliert. Projektgrundlage ist `examples/beispiel-2-netzsegmentierung.md`, hier behandelt wie die echte Doku des Prüflings (IHK zu Leipzig, FISI). Die Antworten des Prüflings waren vorgegeben und sind unverändert übernommen. Die Prüferseite folgt `references/modi.md` (Abschnitt `/fisi-fachgespraech`) und `references/fachgespraech.md`.

---

## Transkript

**Prüfer (Rahmen):** Wir simulieren den Fachgesprächsteil Ihrer Abschlussprüfung Teil 2 (FISI, IHK zu Leipzig). Rahmen laut `ihk-anforderungen.md`: Präsentation und Fachgespräch zusammen höchstens 30 Minuten (V, VO § 20 Abs. 3), die Präsentation dauert in Leipzig 13 bis 15 Minuten (V, L-111). Für das Fachgespräch bleiben damit rund 15 Minuten. Die Untergrenze „mind. 15 min“ ist nur eine DIHK-Empfehlung (E), keine Vorgabe. Bewertet werden Fachhintergrund sowie Argumentation, Begründung und Gesprächsführung (V, L-111). Grundlage ist Ihre Doku zur Netzsegmentierung. Ich stelle eine Frage nach der anderen und frage bei Bedarf einmal nach. Nach jeder Antwort gibt es nur ein Kurz-Feedback, das ausführliche Feedback kommt am Ende.

**Prüfer (Frage 1, projektbezogen):** Warum genau dieses Projekt? Was war der konkrete Auslöser?

**Prüfling:** Weil das Netz halt unsicher war und mein Chef das wollte.

*Kurz-Feedback: Anlass (Sicherheit) und Auftraggeber sind genannt, aber nur als Behauptung. „Unsicher“ ist nicht konkretisiert und nicht belegt.*

**Prüfer (Nachfrage 1):** Der Wunsch Ihres Chefs ist der Auftrag, aber noch keine fachliche Begründung. Warum haben Sie sich für OPNsense entschieden und nicht für die Sophos XGS?

**Prüfling:** Na weil der Chef nicht so viel Geld ausgeben wollte.

*Kurz-Feedback: Das Kostenargument ist ein Ansatz, aber ohne Zahlen, Kriterien und eigene Bewertung. Die Entscheidung wird dem Chef zugeschrieben.*

**Prüfer (Frage 2, technisch/Sicherheit):** Ihr Ziel war, dass Gäste das NAS nicht mehr erreichen. Wie stellen Sie das technisch sicher?

**Prüfling:** VLANs trennen die Netze, dadurch ist es sicher.

*Kurz-Feedback: Das VLAN ist genannt, die Begründung „dadurch ist es sicher“ ist aber zu pauschal.*

**Prüfer (Nachfrage 2):** Angenommen, ein Gerät in VLAN 40 schickt ein Paket an 10.10.20.10, Port 445. Wer entscheidet, ob es ankommt, und welche Regel greift?

**Prüfling:** Hm, die Firewall lässt dann halt nichts durch.

*Kurz-Feedback: Die Firewall ist als entscheidende Instanz genannt, die Richtung stimmt. Es fehlt die konkrete Regel, und „nichts“ ist zu absolut.*

**Prüfer (Frage 3, technisch vertiefend):** Ihre Regel 6 heißt „Default deny“. Was bedeutet das, und warum steht sie ganz unten?

**Prüfling:** Default deny heißt, alles was nicht erlaubt ist, wird blockiert. Deshalb steht die Regel am Ende, weil die Regeln von oben nach unten abgearbeitet werden und die erste passende greift.

*Kurz-Feedback: Korrekt und richtig begründet. Weiter.*

**Prüfer (Frage 4, technisch vertiefend):** Ein Gast verbindet sich und bekommt eine Adresse aus 10.10.40.0/24. Wie läuft die Adressvergabe per DHCP, und wo läuft der DHCP-Dienst in Ihrem Soll-Design?

**Prüfling:** DHCP macht der Router.

*Kurz-Feedback: Ein Gerät ist grob genannt, aber weder konkret benannt noch ist ein Ablauf erkennbar.*

**Prüfer (Nachfrage 3):** Welches Gerät meinen Sie konkret, und wie läuft die Vergabe Schritt für Schritt ab?

**Prüfling:** Weiß ich ehrlich gesagt nicht.

*Kurz-Feedback: Ehrlich, aber die Frage bleibt damit offen. Wir lassen es stehen.*

**Prüfer (Frage 5, Was wäre wenn):** Zum Schluss ein Szenario: Ein Client in VLAN 10 wird mit Ransomware infiziert und verschlüsselt per SMB die Mandantendaten auf dem NAS. Wie gehen Sie vor?

**Prüfling:** Ich würde das Backup zurückspielen.

*Kurz-Feedback: Wiederherstellung ist genannt, aber Eindämmung, Ursachenklärung und die Prüfung des Backups fehlen.*

*Hinweis zum Testaufbau: Mit der achten Antwort endet das Gespräch. Ein echter Prüfer hätte hier nachgefragt: „Was tun Sie, bevor Sie zurückspielen? Woher wissen Sie, dass das Backup sauber ist, und wie lange dauert die Wiederherstellung?“ Diese Nachfrage wurde nicht gestellt.*

---

# Auswertung Fachgespräch-Simulation
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine Notenprognose.

| # | Frage (kurz) | Stufe | Was gut war | Was fehlte |
|---|---|---|---|---|
| 1 | Auslöser des Projekts; Wahl OPNsense statt Sophos (mit Nachfrage) | 1 (Antwort 1: 1, Nachfrage: 1) | Sicherheit als Anlass genannt. Das Kostenargument geht über die Folgekosten in die richtige Richtung (TCO 3 Jahre: OPNsense 1.290 € gegenüber Sophos 3.490 €). | Konkretes Problem aus der Doku (Portscan A1, Schutzbedarf „hoch“, DSGVO), K.-o.-Kriterien, Zahlen. Die Entscheidung wird dem Chef zugeschrieben statt als eigene begründete Wahl vertreten. Die Einmalkosten sprechen sogar für Sophos (1.150 € gegenüber 1.290 €), das Argument trägt nur über die jährlichen 780 € Lizenz. |
| 2 | Wie wird der Zugriff Gast → NAS verhindert (mit Nachfrage zur Regel) | 1 (Antwort 1: 0, Nachfrage: 1) | In der Nachfrage die Firewall als entscheidende Instanz genannt. | Ein VLAN trennt nur auf Layer 2, die Firewall routet und filtert zwischen den VLANs. Keine konkrete Regel (Regel 3, Logging, Test T02). „Lässt nichts durch“ ist falsch: Regeln 1, 2, 4 und 5 erlauben gezielt. |
| 3 | Default deny und Position von Regel 6 | 3 | Definition korrekt. Begründung der Position (Abarbeitung von oben nach unten, erste passende Regel greift) korrekt und knapp. | Nur Feinheiten: Bezug zur eigenen Regel 3 vor Regel 4 und zum Logging von Regel 6 blieb offen (bei starker Antwort bewusst nicht nachgefragt). |
| 4 | DHCP bei mehreren VLANs (mit Nachfrage) | 0 (Antwort 1: 1, Nachfrage: 0) | Ehrlich zugegeben, dass er es nicht weiß. „Ein zentrales Gerät vergibt“ ist nicht falsch. | Gerät nicht benannt, kein Ablauf (DORA), kein Broadcast-/Relay-Konzept, kein Scope pro VLAN. |
| 5 | Ransomware auf Client verschlüsselt NAS | 1 | Wiederherstellung aus dem Backup ist der richtige letzte Schritt. | Eindämmung, Ursache, Prüfung des Backups, RPO/RTO, Meldepflicht, Bezug zur eigenen Regel 1 (SMB erlaubt). Der Doku-Auszug enthält kein Backup-Konzept, der Projektbezug fehlt. Nachfrage testbedingt nicht gestellt. |

Gesamtstufe je Frage = Stand nach der Nachfrage, Einzelstufen in Klammern. Nicht abgefragt (zu wenige Runden): Wirtschaftlichkeit im Detail, Datenschutz, Tagged/Untagged und Native VLAN, Subnetting (/26, /28).

## Wissenslücken

**1. Begründung der Lösungswahl (OPNsense gegen Sophos XGS)**
Eine Entscheidung vertreten Sie im Fachgespräch mit Kriterien, Zahlen und eigener Bewertung, nicht mit „der Chef wollte das“. Ihre Doku liefert das Material: Ist-Zustand mit Portscan-Nachweis (Anlage A1), Schutzbedarf „hoch“ für die Vertraulichkeit, K.-o.-Kriterien (VLAN-Routing, Logging, Budget ≤ 3.000 €) und der TCO-Vergleich über 3 Jahre (1.290 € gegenüber 3.490 €). Wichtig: Bei den Einmalkosten ist Sophos mit 1.150 € günstiger als OPNsense mit 1.290 €. Das Geld-Argument trägt nur über die Lizenz von 780 € pro Jahr. Sie müssen außerdem sagen können, ob sich das Budget von 3.000 € auf die Einmalkosten oder auf die TCO bezieht. Formulieren Sie die Entscheidung in der Ich-Form („Ich habe verglichen …, der Auftraggeber hat bestätigt …“).
Lernempfehlung: Kapitel Ist-Analyse und Entscheidung der eigenen Doku durchgehen. `templates/loesungsvergleich.md` und `templates/nutzwertanalyse.md` als Gerüst nutzen, die TCO mit `scripts/wirtschaftlichkeit.py tco` nachrechnen. Übung: Die Entscheidung in 60 Sekunden mit drei Argumenten und zwei Zahlen vortragen.

**2. VLAN gegen Firewall: Wodurch entsteht die Trennung?**
Ein VLAN trennt Broadcast-Domänen auf Layer 2. Es verhindert nicht, dass ein Gateway zwischen den VLANs routet. In Ihrem Soll-Netz ist die Firewall das Gateway jedes VLANs (Tabelle 1), also entscheidet das Regelwerk (Tabelle 2) über jede Verbindung zwischen den Netzen. Im Fall Gast → NAS greift Regel 3 (VLAN 40 → RFC1918-Netze: verweigern und loggen). Sie steht bewusst vor Regel 4, sonst würde Regel 4 mit Ziel „any“ auch interne HTTP/HTTPS-Ziele für Gäste freigeben. Der Nachweis ist Test T02 mit dem Logeintrag zu Regel 3. Die Firewall arbeitet stateful: Antwortpakete erlaubter Verbindungen laufen automatisch zurück, ohne eigene Regel.
Lernempfehlung: Übung: Für fünf Verbindungen (Gast → NAS, Client → NAS, Client → Drucker, Gast → Internet, Admin → Switch) die greifende Regel mit Nummer nennen. Nachlesen: BSI IT-Grundschutz-Kompendium, Bausteine NET.1.1 (Netzarchitektur und -design) und NET.3.2 (Firewall), jeweils aktuelle Edition; Herstellerdoku von OPNsense zu Firewall-Regeln (Version der eigenen Installation beachten).

**3. DHCP in segmentierten Netzen (DORA, Relay)**
Der Client sendet DHCPDISCOVER als Broadcast, der Server antwortet mit DHCPOFFER, der Client fordert mit DHCPREQUEST an, der Server bestätigt mit DHCPACK (DORA). Vergeben werden IP-Adresse, Netzmaske, Gateway, DNS und Lease-Zeit. Ein Broadcast verlässt sein VLAN nicht. Deshalb braucht jedes VLAN entweder einen eigenen DHCP-Scope auf einem Dienst, der in diesem VLAN erreichbar ist (z. B. auf der Firewall, die in jedem VLAN ein Interface hat), oder einen DHCP-Relay auf dem Gateway, der die Anfrage per Unicast an einen zentralen Server weiterleitet. Welche Variante Ihr Projekt nutzt, steht im Doku-Auszug nicht, das müssen Sie festlegen und begründen. Benennen Sie das Gerät beim Namen (OPNsense) statt „Router“. Geräte mit festen Regeln auf IP-Basis, etwa das NAS (10.10.20.10), brauchen feste Adressen oder Reservierungen.
Lernempfehlung: RFC 2131 (DHCP). Übung: DORA in Wireshark oder Packet Tracer mitschneiden und ein DHCP-Relay im Labor einrichten. Ergänzung in der Doku: Abschnitt „DHCP-Konzept“ mit Scope pro VLAN.

**4. Ransomware-Szenario: Eindämmen vor Wiederherstellen**
Ihre Regel 1 erlaubt den Clients SMB auf das NAS. Die Segmentierung schützt also nicht vor einem infizierten Client in VLAN 10, sie begrenzt vor allem, was Gäste und IoT-Geräte erreichen. Sinnvolle Reihenfolge: (1) eindämmen: Client vom Netz nehmen (Switchport oder Firewall-Regel), Zugriff auf das NAS sperren; (2) Umfang und Ursache klären (Firewall- und NAS-Logs, betroffene Konten); (3) Backup auf Unversehrtheit und Stand vor der Infektion prüfen, idealerweise offline oder unveränderbar; (4) erst nach der Bereinigung zurückspielen, danach Zugangsdaten ändern; (5) Meldepflichten klären: Bei Mandantendaten kann eine meldepflichtige Datenschutzverletzung vorliegen (Art. 33 DSGVO, in der Regel binnen 72 Stunden durch den Verantwortlichen, ein Dienstleister informiert den Verantwortlichen unverzüglich; Einzelfall juristisch klären). Nennen Sie dazu Wiederherstellungsdauer (RTO) und akzeptablen Datenverlust (RPO). Ist Backup nicht Teil Ihres Projekts, sagen Sie das offen und skizzieren trotzdem das Prinzip.
Lernempfehlung: BSI IT-Grundschutz-Bausteine CON.3 (Datensicherungskonzept) und DER.2.1 (Behandlung von Sicherheitsvorfällen), BSI-Veröffentlichungen zu Ransomware, jeweils aktuelle Edition. Übung: Die fünf Schritte frei vortragen.

## Widersprüche zur eigenen Dokumentation

Harte Zahlen- oder Faktenwidersprüche gab es nicht. Es gab diese Abweichungen und Klärungsbedarfe:

- **Antwort 3 gegen Doku:** „Die VLANs machen es sicher“ widerspricht dem eigenen Nachweis. Test T02 weist die Abweisung über Regel 3 mit Logeintrag nach, nicht über die VLAN-Zuordnung.
- **Antwort 4 gegen Tabelle 2:** „Die Firewall lässt nichts durch“ passt nicht zum Regelwerk. Die Regeln 1, 2, 4 und 5 erlauben gezielt Verkehr.
- **Antwort 1 und 2 gegen Doku:** Die Doku begründet den Bedarf mit Portscan (Anlage A1), Schutzbedarf „hoch“ und DSGVO und die Lösung mit K.-o.-Kriterien und TCO, nicht mit dem Wunsch des Chefs. Das Kostenargument ist außerdem nur über die Folgekosten schlüssig, bei den Einmalkosten ist Sophos günstiger.
- **Rolle „mein Chef“:** Laut Doku ist der Kunde die Steuerkanzlei und der Ausbildungsbetrieb der IT-Dienstleister. Unklar ist, wer der „Chef“ ist. Ein Prüfer fragt nach, wer Auftraggeber und wer Entscheider war.
- **Antwort 6 („der Router“):** Im Soll-Design des Auszugs gibt es keinen Router, die Gateways sind die .1-Adressen der VLANs auf der Firewall. Der Consumer-Router gehört zum Ist-Zustand. Zudem wird DHCP im Auszug gar nicht beschrieben, das ist eine Lücke in der Doku, nach der geprüft wird.
- **Antwort 8 (Backup):** Der Auszug enthält kein Backup-Konzept, und die Abgrenzung nennt keines. Wer im Gespräch ein nicht dokumentiertes Backup anführt, lädt zu Fragen ein, die er nicht aus dem Projekt beantworten kann.

## Tipps für das echte Gespräch

- Aufbau jeder Antwort: Aussage, Begründung, Projektbezug. „Regel 3 verweigert Gästen den Zugriff auf interne Netze, weil Gäste nur Internet brauchen; belegt in Test T02.“ Bei Frage 3 hat das funktioniert, bei den Fragen 1, 2 und 4 fehlte es.
- Eigene Entscheidungen auch so formulieren. „Mein Chef wollte das“ weckt Zweifel an der Eigenleistung. Besser: „Ich habe zwei Lösungen anhand von K.-o.-Kriterien und TCO verglichen.“
- Ehrlich zugeben, dass man etwas nicht weiß, ist richtig. Danach laut überlegen und das Wissen anbieten, das man hat („DORA kenne ich nicht auswendig, aber ich weiß, dass der Client zuerst per Broadcast fragt und Broadcasts das VLAN nicht verlassen“). Ein nacktes „Weiß ich nicht“ lässt Punkte liegen.
- Nicht über Themen spekulieren, die nicht im Projekt vorkamen (Backup). Kurz abgrenzen und dann das Prinzip nennen.
- Fachbegriffe sauber verwenden: Router, Firewall und Gateway sind in Ihrem Soll-Design dasselbe Gerät, benennen Sie es. Unterscheiden Sie VLAN (Layer 2) und Regelwerk (Filterung zwischen den Netzen).
- Typische Prüferfragen, die in dieser Runde nicht drankamen und die Sie vorbereiten sollten: Tagged gegen Untagged und Native VLAN, Subnetting (warum /26 für Drucker und /28 für Management, wie viele Hosts), stateful Inspection, warum das Management-VLAN getrennt ist, Datenschutz (die Firewall-Logs enthalten IP-Adressen und damit personenbezogene Daten), ehrliche Einordnung der Wirtschaftlichkeit (keine Amortisation, Nutzen über Schutzbedarf).
- Die Bewertung des Fachgesprächs betrifft laut Merkblatt Fachhintergrund sowie Argumentation, Begründung und Gesprächsführung (V, L-111). Ihre größte Schwäche in dieser Runde war die Begründung, nicht das Grundwissen: Bei Default deny war die Antwort sicher.
