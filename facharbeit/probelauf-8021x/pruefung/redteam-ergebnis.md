# Redteam: zehn Prüferfragen zur 802.1X-Doku (Probelauf)

Modus `/fisi-redteam`, Art B (IHK-Abschlussprojekt). Gelesen habe ich die ganze Doku, den Antrag (nur Stichwortabgleich) sowie `SKILL.md` und `modes/redteam.md`. Die Referenzen aus der Ladeliste (`qualitaetspruefung.md` usw.) habe ich nicht gelesen, weil du das Ausgabeformat selbst vorgegeben hast. Deshalb gibt es keine Rubrik und keine Schweregrade. `check_doc.py` endet mit Exit 0: 0 Floskeln, keine Rechen- und keine Gliederungsfehler, rund 19 Seiten. Die Nutzwertanalyse inklusive beider Sensitivitätsrechnungen habe ich von Hand nachgerechnet, die Zahlen stimmen. Die Projektakte ist nicht ergänzt, weil du „nichts ändern“ wolltest.

*Das ist eine Simulation zur Vorbereitung, keine IHK-Bewertung.*

## Die zehn Fragen

1. **„Sie haben für jeden Drucker und jedes Telefon ein aktives AD-Konto angelegt. Benutzername und Kennwort sind beide die MAC-Adresse, und die Kennwortrichtlinie haben Sie dafür abgeschwächt. Was kann man mit so einem Konto außer RADIUS noch machen?“**
   Belegt in `projektdokumentation.md:279`. Es steht nirgends, dass Domänenanmeldung, LDAP-Bind oder Kerberos für diese Konten gesperrt sind. Wer eine MAC-Adresse vom Etikett abliest, hat damit Zugangsdaten zur Domäne. Dazu kommt: Die Firewall-Regel von VLAN 20 nach VLAN 10 ist ungeklärt (Z. 281). Die Lücke aus 3.1 ist also nicht beseitigt, sondern nur verschoben.

2. **„Abschnitt 8.1 sagt: drei Wartungsfenster statt zwei. Antrag (Z. 15) und Ihr Abschnitt 1.4 planen aber schon drei. Was stimmt?“**
   Das ist ein harter Widerspruch zwischen Antrag und Doku. Ein zweiter: Der Antrag nennt *je Standort* zwei Core-Switches, die Doku nur „zwei Core-Switches“ (Z. 29).

3. **„Laut Ihrer Tabelle 13 gibt es in sieben von acht Phasen exakt 0 h Abweichung, obwohl die CA laut 8.1 ‚zusätzlich zum Antrag‘ dazukam. Wie geht das?“**
   Die Abweichung soll durch eine Zusatz-CA und ein zusätzliches Wartungsfenster entstanden sein, aber nur in der Umsetzung tauchen +0,5 h auf. Das liest sich wie ein passend gemachter Zeitplan. Dazu passt die unklare Puffer-Stunde (Z. 436).

4. **„Was passiert in Plagwitz, wenn DC02 ausfällt und gleichzeitig der IPsec-Tunnel? Und funktioniert dann noch der Notruf?“**
   Es gibt kein Critical-VLAN und keinen Test dafür (Z. 287, 401). Die Telefone hängen per MAB am NPS, also fällt die Telefonie mit aus. Nachfrage: Im Ausblick schreiben Sie selbst, dass NPS auf Domänencontrollern das schützenswerteste System direkt zu den Switches öffnet (Z. 466). Warum haben Sie es trotzdem so gebaut, und warum fließt das nicht in die Nutzwertanalyse ein?

5. **„A2 ist nur bei 12 von 14 Geräten nachgewiesen, A4 nur an einem von fünf Switches. Abgenommen hat Ihr eigener Teamleiter, nicht die Kanzleileitung wie im Antrag. Ist das eine Abnahme durch den Auftraggeber?“**
   Belegt in Z. 394–396 und 411. Der Auftragnehmer hat seine eigene Leistung abgenommen, obwohl Muss-Anforderungen offen waren. Vorbehalte im Protokoll stehen auf OFFEN.

6. **„Tabelle 4 zählt 8 IP-Telefone. In T5 war eines davon ‚nicht inventarisiert‘. Woher kommt dann die 8?“**
   Belegt in Z. 125 und 376. Entweder stimmt das Mengengerüst nicht oder die Erklärung zu T5. Nachfrage: Die Nacharbeit war genau die manuelle MAC-Pflege, deren Wegfall Ihre Amortisation trägt.

7. **„Wer spart hier eigentlich Geld?“**
   Gerechnet wird aus Sicht von Nordlicht (Z. 168). Wird die Portpflege dem Kunden aber je Ticket berechnet, verliert Nordlicht 1,65 h × 95 €/h Umsatz, statt 63,25 € zu sparen. Ihr eigener PRÜFEN-Marker (Z. 184) ist hier der Kern der Rechnung. Außerdem vergleichen Sie interne Sachkosten mit dem Budget des Kunden (Z. 166). Aufbau und Betrieb von CA01 fehlen in den Kosten. Die 0,5 h neuer Aufwand sind nicht begründet.

8. **„Sie geben dem Kriterium ‚Vorhandenes Wissen‘ 8 zu 3 Punkten. Worauf stützt sich das?“**
   Die Begründungen sind OFFEN (Z. 239, 242). „Funktionsumfang (Gastportal, Profiling)“ ist keine Anforderung, wird aber mit 15 % gewichtet. Den RADIUS-Server haben Sie vor dem Verfahren gewählt und relativieren danach selbst die AD-Integration (Z. 249). Die Sensitivitätsanalyse verschiebt nur Gewichte, die Sie selbst gesetzt haben. Ein Prüfer fragt hier: Ist die Analyse passend gerechnet?

9. **„Die Sperrliste gilt 7 Tage. Wer überwacht sie nach Projektende, und was passiert am achten Tag?“**
   Läuft die Sperrliste ab, schlägt jede EAP-TLS-Anmeldung fehl und ganz Plagwitz landet in VLAN 40 (Z. 307). Der PKI-Betrieb ist aber ausgeschlossen (Z. 67, 467): Sie bauen eine produktive Root-CA auf, die dauerhaft online ist, und erklären ihren Betrieb für nicht zuständig. Dazu kommt: Ein gesperrtes Gerät bleibt ohne CoA am Netz, das Reauth-Intervall ist unbekannt. Der Bereitstellungsport steht statisch auf VLAN 10, das ist genau die Lücke aus dem Anlass des Projekts. Wer hat Zugang zum IT-Raum?

10. **„Was haben Sie selbst entschieden und konfiguriert, und warum testen Sie erst eine bzw. zwei Wochen nach der Umstellung?“**
    Die Firewall-Regeln, von denen A3 vollständig abhängt, hat Herr Lenk gesetzt (Z. 347). Die Herkunft der Kriterien T6/T8 und die Vier-Augen-Prüfung sind OFFEN (Z. 201, 343). Die Switches liefen ab 06./13.03. produktiv, getestet wurde am 20.03. T3 prüft nur Ping und SMB, also weder DNS, LDAP, RDP noch Management-Oberflächen (Z. 405). Ob Notebooks hinter den Telefonen hängen, ist offen (Z. 283). Falls ja, fehlt dem Konzept der Multi-Auth-Modus am Port komplett.

## Die drei Fragen, vor denen du dich am meisten fürchten solltest

- **Frage 1 (MAB-Konten):** Sie stellt die Sicherheitsaussage des ganzen Projekts infrage, und du hast sie selbst dokumentiert.
- **Frage 4 (Ausfall, Notruf, NPS auf den DCs):** Der Ausblick gibt die Schwäche zu, aber die Entscheidung erklärt er nicht.
- **Frage 5 (Abnahme):** Muss-Anforderungen sind offen, und die eigene Firma hat abgenommen. Das kostet direkt Punkte bei der Qualitätssicherung.

Nebenbei aufgefallen:
- Abschnitt 7.2 nennt die Administratordoku als Grundlage der Einweisung, sie ist aber leer.
- Die IT-Verantwortliche heißt mal „Frau Oelschläger“, mal „der IT-Verantwortliche … er“ (Z. 242, Antrag Z. 63).