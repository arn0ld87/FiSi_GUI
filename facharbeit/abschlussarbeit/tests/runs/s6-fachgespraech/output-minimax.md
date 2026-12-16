# Fachgespräch-Simulation – Netzsegmentierung mit VLANs und Firewall

> **Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.**

**Modus:** `/fisi-fachgespraech` · **Prüfung:** Teil 2 Projektarbeit, Fachinformatiker/-in Systemintegration, IHK zu Leipzig
**Grundlage:** `examples/beispiel-2-netzsegmentierung.md` (wird hier als Projektdokumentation des Prüflings behandelt)
**Rolle:** Prüfer der IHK zu Leipzig (Projektbetreuer / Prüfungsausschuss) – Anrede im Gespräch „Sie"

---

## 1. Grundlage und Rahmen

| Punkt | Angabe | Status/Quelle |
|---|---|---|
| Projektgegenstand | Segmentierung eines flachen Netzes (192.168.1.0/24) in 5 VLANs, zentrale Firewall mit Logging, Gast-VLAN ohne Zugriff auf das Mandanten-NAS | Doku, Steckbrief |
| Dokumentierter Stand | Auszug: Steckbrief, IP-Adressplan, Firewall-Regelwerk (6 Regeln), Entscheidung/Wirtschaftlichkeit, Tests T02/T04 | Doku (Auszug) |
| Gesamtdauer | Präsentation + Fachgespräch **max. 30 min** | V (VO § 20 Abs. 3) |
| Präsentation | max. 15 min, in Leipzig 13–15 min | V (VO § 20 Abs. 3; L-111) |
| Fachgespräch | **mind. 15 min** | E (DIHK-UE) |
| Bewertungsraster | Beherrschung des Fachhintergrundes; Argumentation, Begründung, Gesprächsführung (ohne Punkte) | V (L-111) |
| Fragenlizenz | Fragen zum durchgeführten Projekt und zur Dokumentation, Nachfragen zu fachlichen Aspekten und daraus folgenden Grundkenntnissen ausdrücklich erlaubt | V (L-111) |
| Ablauf | Einstieg mit offener Projektfrage, dann 6 Hauptfragen (2 davon mit vertiefender Nachfrage), Fragenmix projektbezogen / technisch / wirtschaftlich / Sicherheit, Abschluss mit Auswertung | `references/fachgespraech.md` |

**Mechanische Vorprüfung der Grundlage** (`python3 scripts/check_doc.py examples/beispiel-2-netzsegmentierung.md`, Exit 0):
Umfang 502 Wörter / ca. 1,5 Seiten Fließtext; 0 offene Platzhalter; 0 Geheimnisse; 0 Summenfehler; 0 Floskeln; Abbildungen/Tabellen: Verweise auf **Abb. 9** und **Abb. 10** ohne entsprechende Abbildung im Auszug, 5 Tabellen, davon nur 3 mit Beschriftung „Tabelle N: …".
*Hinweis:* Der Umfangswert bezieht sich auf den **Auszug**, nicht auf die vollständige Doku (Textteil 15–25 Seiten lt. L-149). Die Skriptwerte sind keine Aussage über Abgabefähigkeit; fachliche Bewertung erfolgt mündlich. Kein Internetzugang in dieser Sitzung – IHK-Stand 23.10.2026 aus `references/ihk-anforderungen.md`, keine Aktualisierungsprüfung.

---

## 2. Gesprächsverlauf

### Frage 1 – Projektbezogen (Einstieg)

*Kategorie: Warum genau dieses Projekt? · Bezug: Steckbrief „Ausgangslage/Problem", Ist-Protokoll Anlage A1*

**Prüfer:** „Erzählen Sie mir zuerst, warum genau dieses Projekt entstanden ist. Was war der konkrete Auslöser, und was hat das bei Ihrem Kunden ausgelöst?"

**Prüfling:** „Weil das Netz halt unsicher war und mein Chef das wollte."

**Kurz-Feedback:** Den Anlass haben Sie benannt, aber ohne jeden Bezug zu Ihrem Nachweis.

---

### Frage 2 – Wirtschaftlich / Entscheidungsfindung

*Kategorie: Alternativen und Kriterien · Bezug: Tabelle 3 (TCO über 3 Jahre), K.-o.-Kriterien*

**Prüfer:** „Sie haben OPNsense gegen eine kommerzielle Alternative abgewogen. Warum ist es OPNsense geworden – und welches Kriterium hat den Ausschlag gegeben?"

**Prüfling:** „Na weil der Chef nicht so viel Geld ausgeben wollte."

**Kurz-Feedback:** Ein Kostenargument ist angesetzt, aber ein Kriterienvergleich fehlt.

---

### Frage 3 – Technisch (DHCP)

*Kategorie: DHCP in VLANs · Bezug: IP-Adressplan, Gateways 10.10.x.1*

**Prüfer:** „In Ihrem IP-Adressplan hat jedes VLAN ein eigenes Gateway. Wie bekommen die Geräte im Gast-VLAN 40 ihre IP-Adresse – und wo läuft der DHCP-Dienst in Ihrem Projekt?"

**Prüfling:** „DHCP macht der Router."

**Kurz-Feedback:** Sie haben ein Gerät benannt, aber nicht die Dienststelle und nicht den Ablauf.

**Nachfrage (Prüfer):** „Angenommen, der DHCP-Dienst läuft in einem anderen VLAN als der Client: Wie erreicht die DHCP-Anfrage aus VLAN 40 den Server – und was passiert mit dem Ziel, wenn die Antwort zurückkommt?"

**Prüfling:** „Weiß ich ehrlich gesagt nicht."

**Kurz-Feedback:** Ehrlich ist besser als Raten – in der Prüfung trägt es aber nicht.

---

### Frage 4 – Technisch (Firewall-Trennung Gäste → NAS)

*Kategorie: Wie trennt das Regelwerk die VLANs? · Bezug: Regel 3 und 4, Test T02*

**Prüfer:** „In Ihrer Doku steht selbst, dass VLANs allein nichts trennen, solange zwischen ihnen frei geroutet wird. Wie wird im Projekt also verhindert, dass das NAS aus dem Gast-VLAN erreichbar ist?"

**Prüfling:** „VLANs trennen die Netze, dadurch ist es sicher."

**Kurz-Feedback:** Das ist die genaue Aussage, gegen die sich Ihre eigene Doku abgrenzt.

**Nachfrage (Prüfer):** „Nehmen wir ein konkretes Paket: VLAN 40 an das NAS 10.10.20.10 auf TCP 445. Wer entscheidet in Ihrem Regelwerk über dieses Paket, und nach welchem Kriterium?"

**Prüfling:** „Hm, die Firewall lässt dann halt nichts durch."

**Kurz-Feedback:** Die richtige Instanz ist genannt, das Entscheidungsverfahren Ihres Regelwerks nicht.

---

### Frage 5 – Technisch (Regelwerk, Default deny)

*Kategorie: Firewall-Regeln und Reihenfolge · Bezug: Regel 6 „any → any → any, verweigern + loggen"*

**Prüfer:** „In Ihrem Regelwerk steht als letzte Regel ‚any – any – any, verweigern'. Was bedeutet Default deny, und warum muss diese Regel dort unten stehen?"

**Prüfling:** „Default deny heißt, alles was nicht erlaubt ist, wird blockiert. Deshalb steht die Regel am Ende, weil die Regeln von oben nach unten abgearbeitet werden und die erste passende greift."

**Kurz-Feedback:** Definition und Reihenfolge sitzen – es fehlt der Bezug zu Ihrer konkreten Regel und zum Logging.

---

### Frage 6 – Sicherheit / Was wäre wenn

*Kategorie: Ransomware im Mandanten-VLAN · Bezug: Schutzbedarf „hoch" (Vertraulichkeit), DSGVO-Bezug, Mandantendaten*

**Prüfer:** „Sie schreiben, dass die Mandantendaten einen hohen Schutzbedarf haben. Angenommen, im Mandanten-VLAN wird ein Client von Ransomware verschlüsselt: Was tun Sie – und in welcher Reihenfolge?"

**Prüfling:** „Ich würde das Backup zurückspielen."

**Kurz-Feedback:** Das Ziel der Wiederherstellung ist benannt, die ersten Schritte und die Randbedingungen fehlen.

---

## 3. Auswertung

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

Bewertet wird der Stand nach eventuellen Nachfragen (Skala 3–0, Stufen in Klammern = Stand nach der Nachfrage).

| # | Frage (kurz) | Stufe | Was gut war | Was fehlte |
|---|---|---|---|---|
| 1 | Warum dieses Projekt / Auslöser | 1 | Auslöser benannt, thematischer Bezug zum eigenen Vorhaben vorhanden | Kein konkreter technischer Befund (Gäste/IoT erreichen das Mandanten-NAS, Portscan im Ist-Protokoll Anlage A1), keine Schutzziele/Schutzbedarf, „Chef wollte" ist keine Begründung, keine Ziel-/Nutzenangabe, keine Abgrenzung – wird der Sprechende, nicht die Prüfungskommission adressiert |
| 2 | Warum OPNsense statt Sophos XGS | 1 | Kostenargument überhaupt berührt, also wirtschaftliche Dimension erkannt | Keine K.-o.-Kriterien, kein TCO-Vergleich über 3 Jahre (1.290 € vs. 3.490 €) aus der Doku, keine Unterscheidung Einmal-/Lizenzkosten, kein Funktionsumfang, keine Aussage zur fehlenden monetären Amortisation (Risikoreduktion statt Einsparung) |
| 3 | DHCP im Gast-VLAN / Ort des Dienstes | 1 | Zuordnung DHCP → Gateway-Gerät ist in der Richtung richtig | Dienststelle nicht präzise benannt (Firewall/OPNsense statt „Router"), keine DHCP-Scopes je VLAN, kein Bezug zum Adressplan 10.10.40.0/24, kein Ablauf (DORA), keine DHCP-Optionen/Reservierungen, keine Aussage, wer den Dienst im Projekt betreibt |
| 4 (Nachfrage) | DHCP über VLAN-Grenzen | 0 | Ehrliche Antwort statt geraten – vermeidet groben Fachfehler | Kein Wissen zu DHCP-Relay/IP-Helper, kein Verständnis der Broadcast-Domäne, keine Strategie „laut überlegen und an den Projektbezug ankoppeln" |
| 5 | Wie verhindern Gäste den NAS-Zugriff | 0 | Thema VLAN-Trennung aufgegriffen | **Widerspruch zur eigenen Doku:** Die Aussage dreht die Kausalität um; VLAN allein ist hier keine Sicherheitsmaßnahme. Keine Firewall-Regel 3 (VLAN 40 → RFC1918 verweigern + loggen), kein Least Privilege, kein Bezug zum Negativtest T02, keine Sicherheitswirkung der Firewall benannt |
| 6 (Nachfrage) | Wer entscheidet das Paket 40 → 10.10.20.10:445 | 0 | Richtige Instanz (Firewall) genannt | „lässt halt nichts durch" ist sachlich falsch: Es wird nach Regeln und Auswertungsreihenfolge entschieden, nicht pauschal blockiert; keine zustandsbehaftete Prüfung, kein First-Match-Bezug, kein Logging, kein Verweis auf die konkrete Regel |
| 7 | Default deny und Position der Regel | 2 | Definition fachlich korrekt, First-Match-Prinzip sicher und begründet benannt, Reihenfolgebegründung stimmt | Kein Bezug zur konkreten Regel 6 („any – any – any, verweigern **+ loggen**"), Logging/Beweissicherung nicht erwähnt, kein Hinweis auf zustandsbehaftete Prüfung bestehender Verbindungen, keine Wirkung auf den Negativtest T02 |
| 8 | Ransomware im Mandanten-VLAN | 1 | Richtige Richtung: Wiederherstellung aus Backup ist der letzte Schritt | Keine Reihenfolge: zuerst Eindämmung (Client isolieren, Segment trennen, Prüfung auf weitergehende Infektion), keine RPO/RTO, keine Aussage zu 3-2-1 / unveränderbarem Offline-Backup, kein Restore-Test-Nachweis, kein Umgang mit Mandantendaten/DSGVO, kein Bezug zum im Projekt belegten Stand |

**Verteilung:** Stufe 3: 0 · Stufe 2: 1 · Stufe 1: 4 · Stufe 0: 3 (Hauptfragen und Nachfragen zusammengezählt)
**Fachlicher Eindruck:** Das Projektthema wird beherrscht, die *Begründung* nicht. Drei IHK-Kriterien sind dadurch nicht belegt: „Variantenvergleich/Entscheidungsfindung" (3 P.), „Wirtschaftlichkeit/Kosten-Nutzen-Analyse" (4 P.) und der fachliche Hintergrund der Projektdurchführung (4 P.). Erschwerend: die Antworten 5 und 6 widersprechen der eigenen Dokumentation – das ist der teuerste Fehlertyp, weil er die Glaubwürdigkeit der Doku insgesamt angreift.

---

## 4. Wissenslücken

**1. VLAN-Trennung vs. Firewall-Regelwerk (Inter-VLAN-Routing)**
Ein VLAN trennt die Broadcast-Domäne (Layer 2) – Geräte in verschiedenen VLANs können sich ohne Router nicht direkt adressieren. Sobald die Firewalls zwischen den VLANs geroutet wird, entsteht wieder eine durchgehende Erreichbarkeit, wenn keine Filterung dazwischenliegt. Erst die ACL der Firewall entscheidet dann, welcher Verkehr zwischen den Segmenten fließen darf. Im Projekt ist deshalb die Firewall das sicherheitsrelevante Element, das VLAN nur die Zuordnungs- und Strukturierungsebene. Üben: Skizze „Gast-VLAN → Gateway → Routing → Firewall-Regel 3 → NAS" mit jedem Hop.

**2. Firewall: Auswertungsreihenfolge, Zustand, Logging**
Regelwerke werden in der Reihenfolge der Liste ausgewertet; es gewinnt die erste passende Regel, spätere Regeln werden nicht mehr geprüft. Eine zustandsbehaftete Prüfung (stateful inspection) führt über bestehende Verbindungen einen Sitzungszustand mit, sodass Antwortpakete erlaubt sind, ohne sie als eigene Regel zu erfassen. Das Default-deny ist die letzte Regel und wirkt als Auffangnetz für alles, was keine frühere Regel erlaubt. Das „+ loggen" ist fachlich kein Detail, sondern die Beweissicherung für den Negativtest T02. Üben: die sechs Regeln der Doku in dieser Reihenfolge mündlich durchgehen und je Regel Quelle, Ziel, Dienst, Aktion, Begründung nennen.

**3. DHCP in mehreren VLANs (DORA, Scopes, Relay)**
DHCP läuft als UDP/IP-Protokoll in der Broadcast-Domäne; ein Client sendet seine Anfrage per Broadcast, ein Relay im Client-VLAN leitet sie zum DHCP-Server in einem anderen VLAN weiter (DHCP-Relay/IP-Helper). Die Vergabe folgt DORA: Discover, Offer, Request, Acknowledge – mit Leasedauer und Optionen (Gateway, DNS, Domain). Je VLAN wird ein eigener Scope mit Adressbereich und reservierten Adressen (Printer, APs, Gateways) gepflegt; der Pool überschneidet sich nicht mit statischen Adressen. Üben: für VLAN 40 einen Scope 10.10.40.0/24 mit Reservierungen für Gateway und AP skizzieren.

**4. Least Privilege im Gast- und Mandanten-Segment**
Die Anforderung ist nicht „Gäste dürfen nicht ins NAS", sondern „Gäste dürfen überhaupt nicht in RFC1918-Netze", umgesetzt über eine Deny-Regel plus Protokollierung; Clients aus VLAN 10 dürfen genau den einen benötigten Dienst (TCP 445 zum NAS), Drucker aus VLAN 30 dürfen IPP/RAW. Das ist der Unterschied zwischen einer Blacklist (VLAN 40 → RFC1918 verweigern) und einer Whitelist (nur erlaubte Ports freigeben). Üben: für jedes VLAN notieren, welche Ports in welche Richtung erlaubt sind und warum.

**5. Ransomware-Notfall: Eindämmen, dann wiederherstellen**
Der erste Schritt ist nicht die Wiederherstellung, sondern die Eindämmung: betroffenen Client isolieren, betroffene Zugangsdaten und Schlüssel sperren, Segment-/VLAN-Grenze prüfen, Ursache und Ausbreitungsweg klären. Danach stellt man aus einer vertrauenswürdigen Kopie wieder her und prüft die Datenintegrität. RPO (zulässiger Datenverlust) und RTO (zulässige Ausfallzeit) müssen vorher festgelegt sein, damit man weiß, ob die letzte Sicherung überhaupt reicht. Ein Backup ohne Restore-Test ist kein Nachweis; zusätzlich braucht es nach der 3-2-1-Regel mindestens eine getrennte, möglichst unveränderbare Kopie (Offline/Immutable), sonst verschlüsselt die Ransomware mit. Üben: für das eigene Projekt ein einseitiges Notfallblatt mit Reihenfolge, Verantwortlichen und RPO/RTO schreiben.

**6. Wirtschaftlichkeit ohne erfundene Einsparung**
Ein Vergleich von Alternativen braucht K.-o.-Kriterien (hier: einmaliges Budget ≤ 3.000 €, VLAN-Routing, Logging) und anschließend einen TCO über die Nutzungsdauer (einmalig + jährlich × Jahre), nicht nur einen Preis. Im vorliegenden Projekt ist ausdrücklich **keine** monetäre Amortisation möglich, weil das Projekt ein Risiko senkt statt laufende Kosten zu sparen – das ist eine zulässige und starke Aussage, wenn man den Nutzen über Schutzbedarf und die Folgen eines Datenabflusses (DSGVO) begründet und keine Schadenssummen erfindet. Üben: die Tabelle 3 der Doku in 60 Sekunden ohne Zahlenlücke vorlesbar machen.

**7. Begründungslogik: Auslöser → Befund → Ziel → Abgrenzung**
Eine tragfähige Projektbegründung folgt vier Schritten: konkreter Anlass (Auftrag des Kunden), belegter Befund aus dem Ist-Zustand (hier: Portscan aus dem Gäste-WLAN auf NAS, Port 445, dokumentiert in Anlage A1), daraus abgeleitetes Ziel (Gäste isolieren, nur TCP 445 aus VLAN 10, Logging) und die Abgrenzung des Auftrags (keine Neuverkabelung, kein WLAN-Controller-Tausch, keine Änderung an der Mandanten-Software). Formulierungen wie „das war unsicher" oder „der Chef wollte" ersetzen keinen Beleg und wirken in der IHK-Bewertung unvorbereitet. Üben: die Ausgangslage in drei Sätzen ohne Stichworte sprechen.

---

## 5. Widersprüche zur eigenen Dokumentation

1. **„VLANs trennen die Netze, dadurch ist es sicher."** – Die Doku sagt ausdrücklich das Gegenteil („VLANs allein trennen nichts, solange zwischen ihnen frei geroutet wird – die Firewallregeln sind der Kern"). Diese Antwort ist die gefährlichste im Gespräch, weil sie die eigene Architekturargumentation umkehrt.
2. **„DHCP macht der Router."** – Im Ist-Zustand nennt die Doku einen Consumer-Router, im Soll eine zentrale Firewall; die Antwort benennt nicht, welcher Dienst im Projekt DHCP übernimmt, und bleibt damit unbelegt. Die Tabelle mit den Gateways lässt offen, ob die Firewall auch das Gateway übernimmt – im echten Gespräch muss das eindeutig sein.
3. **„Die Firewall lässt dann halt nichts durch."** – Zu pauschal und ohne Regelbezug; die Doku sieht Regeln mit erlaubten Ausnahmen, zustandsbehaftete Prüfung und Logging vor. Pauschale Sätze werden in der Nachfrage sofort aufgelöst.
4. **„Ich würde das Backup zurückspielen."** – Im vorliegenden Doku-Auszug gibt es kein Backup- und kein Restore-Konzept sowie keinen Restore-Test. Die Antwort stützt sich damit auf einen im Nachweis nicht abgebildeten Stand; im echten Gespräch wäre zu klären, ob Backup Projektgegenstand war oder nicht.
5. **„Weil das Chef wollte."** – Adressat der Begründung sind nicht der eigene Chef, sondern die IHK. Die Begründung muss an den dokumentierten Befund (Anlage A1) und den Schutzbedarf anknüpfen; die Aussage trifft zudem die Rolle des Ausbildungsbetriebs gegenüber der Steuerkanzlei als Kunde falsch.

---

## 6. Tipps für das echte Gespräch

- **Immer mit der Doku arbeiten, nicht aus dem Gedächtnis:** „Im Ist-Protokoll in Anlage A1 ist dokumentiert, dass …" – das wirkt prüfungssicher und beantwortet die Frage gleichzeitig.
- **Feste Reihenfolge bei jedem technischen Thema:** VLAN → Gateway/Routing → Firewall-Regel (Quelle, Ziel, Dienst, Aktion) → Wirkung → Test/Nachweis. Bei Frage 5 fehlte genau die Kette nach der Firewall-Regel.
- **Default deny als Vier-Satz-Kette bereithalten:** Bedeutung → Reihenfolge/First Match → zustandsbehaftete Prüfung → Logging. Genau eine Kette, in jeder Fachfrage einsetzbar.
- **Wirtschaftlich ohne Druck antworten:** „Wir haben kein monetäres Amortisationsziel, das Projekt senkt ein Risiko" ist fachlich richtig und wird nicht als Schwäche gewertet – anders als eine erfundene Einsparung.
- **Bei Wissenslücken sichtbar denken:** Der Prüfer bewertet Gesprächsführung ausdrücklich mit. Kein Schweigen, kein Raten: laut eingrenzen („Das ist die DHCP-Relay-Problematik, die ich im Projekt über … gelöst habe") oder ehrlich benennen, was nicht geklärt ist, und den Bezug zum Projekt aufrechterhalten.
- **Zum Kunden sprechen, nicht zum Betrieb:** In der IHK-Prüfung ist die Steuerkanzlei der Kunde; Formulierungen wie „mein Chef" wirken unvorbereitet und organisatorisch ungenau.
- **Aussagekraft statt Füllwörter:** „halt", „irgendwie", „dadurch ist es sicher" sind im Transkript die Stellen, an denen der Prüfer weiterfragt. Jede Formulierung sollte eine überprüfbare technische Aussage enthalten.

---

## 7. Offene Punkte / Nachfragen an dich

- **Vollständige Projektdoku fehlt:** Vorliegend ist nur ein Auszug (Steckbrief, IP-Adressplan, Regelwerk, Wirtschaftlichkeit, Tests T02/T04). Umfang, Anlagen (Abb. 9/Abb. 10), Kunden-/Administratordokumentation und die Eigenleistungsanteile lassen sich daran nicht prüfen – für die nächste Simulation brauche ich den Volltext.
- **Abb. 9 / Abb. 10:** `check_doc.py` meldet Verweise ohne zugehörige Abbildung; im Auszug fehlen sie. Klären, ob sie in der Volltextdoku bzw. den Anlagen vorhanden sind.
- **Tabellenbeschriftungen:** 5 Tabellen, nur 3 mit „Tabelle N: …" – die beiden TCO-/Regelstabellen sauber beschriften.
- **DHCP-Architektur ist in der Doku nicht festgelegt:** Der Auszug sagt nicht, ob die Firewall (OPNsense) DHCP je VLAN selbst bedient oder ein Relay nutzt, und ob das Gateway die Firewall ist. Diese Frage muss im Dokument eindeutig stehen, sonst ist Frage 3 im echten Gespräch nicht sauber beantwortbar.
- **Backup ist nicht Teil des dokumentierten Projektumfangs:** Für Frage 6 entweder einen belegten Stand ergänzen (Backup-Konzept, RPO/RTO, Restore-Test) oder in der Doku ausdrücklich abgrenzen.
- **Projektakte:** Im Skill wird sie bei Prüfmodien am Ende angeboten. Für Folge-Simulationen wäre sie sinnvoll (Fakten mit Status BELEGT / ANGABE / OFFEN), damit belastbare Antworten von Annahmen getrennt bleiben.
- **Anzahl der Hauptfragen:** Der Antwortvorrat hat nur 6 Hauptfragen getragen (2 davon mit Nachfrage) – die im Skill vorgesehenen 8–12 Hauptfragen waren mit den vorgegebenen Antworten nicht abdeckbar; Nachfragen ohne zugehörige Antwort wurden deshalb weggelassen.
- **Annahme:** Die Beispieldatei trägt im Skill den Marker „FIKTIVES LERNBEISPIEL"; sie wurde auftragsgemäß als echte Prüflingsdoku behandelt.
- **Vorgabestand:** IHK-Unterlagen wurden in dieser Sitzung nicht online nachgeladen; alle Rahmen- und Fristangaben stammen aus `references/ihk-anforderungen.md` (Recherchestand 23.10.2026). Ob ein neueres Merkblatt oder ein abweichender Genehmigungsbescheid vorliegt, ist offen.
