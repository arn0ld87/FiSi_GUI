# Fachgespräch (Prüferrolle: kritisch nachhakend)


## Jonas (Testantwort)

(Start mit projektdokumentation.md)

## KI

Ich lese zuerst den Skill, die Modusdatei und die Projektdokumentation.

## KI

**Fachgespräch-Simulation, Modus `/fisi-fachgespraech`**

*Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*

- **Grundlage:** Ihre `projektdokumentation.md` zur zentralen Überwachung bei der Mühlgrund Verpackungen GmbH, dazu die Projektakte.
- **Rolle des Ausschusses:** keine besondere, wir fragen als Prüfungsausschuss.
- **Prüferrolle:** kritisch nachhakend. Es geht vor allem um Widersprüche, Begründungen und die Grenzen Ihrer Lösung.
- **Dauer:** Präsentation und Fachgespräch dauern zusammen höchstens 30 Minuten. Die Präsentation soll höchstens 15 Minuten dauern, für das Gespräch sind mindestens 15 Minuten üblich (Empfehlung). Die Zeit messen Sie bitte selbst.
- **Ablauf:** Es gibt 6 bis 8 Hauptfragen, immer eine pro Nachricht, bei Bedarf mit Nachfragen. Nach jeder Antwort bekommen Sie ein kurzes Feedback, die ausführliche Bewertung folgt am Ende. Mit „Auswertung“ oder „Zeit um“ beenden Sie das Gespräch jederzeit.

Antworten Sie am besten so, wie Sie es mündlich tun würden, und ohne in der Dokumentation nachzuschlagen.

---

**Frage 1**

Guten Tag, danke für Ihre Präsentation. Steigen wir gleich bei der Abnahme ein. In Kapitel 7.1 schreiben Sie, der IT-Leiter habe bestätigt, dass alle Anforderungen erfüllt sind. Eine Ihrer Muss-Anforderungen ist A5, die zusätzliche SMS bei kritischen Systemen.

Wie haben Sie nachgewiesen, dass diese Anforderung erfüllt ist?

## Jonas (Testantwort)

Das Modem hat sich im Netz angemeldet und die Regel ist eingerichtet. Einen eigenen Testfall habe ich dafür nicht gemacht, das ist mir durchgerutscht.

## KI

**Kurz-Feedback:** Gut, dass Sie die Lücke offen zugeben; ein angemeldetes Modem und eine eingerichtete Regel belegen aber noch nicht, dass im Ernstfall eine SMS ankommt.

**Nachfrage zu Frage 1**

Sie sagen, das Modem war angemeldet und die Regel eingerichtet. Nehmen wir an, heute Nacht um 2 Uhr fällt HV01 aus, und auf dem Diensthandy kommt nichts an.

An welchen Stellen zwischen Checkmk und dem Handy kann die Meldung hängen geblieben sein, obwohl beides stimmt?

## Jonas (Testantwort)

Es kann sein, dass HV01 das Merkmal für kritische Systeme nicht hat, dann gilt die Regel nicht. Oder die Handynummer ist beim Konto falsch eingetragen. Oder im Serverraum ist der Empfang schlecht. Ich würde zuerst in Checkmk schauen, ob die Benachrichtigung verschickt wurde.

## KI

**Kurz-Feedback:** Das war deutlich stärker: drei plausible Fehlerquellen aus Ihrem eigenen Aufbau und ein sinnvoller erster Prüfschritt; den Weg nach dem Versand aus Checkmk hätten Sie noch genauer aufteilen können.

**Frage 2**

Kommen wir zur Wirtschaftlichkeit. In Kapitel 3.2.2 teilen Sie 2.558 € durch 319 € im Monat und schreiben, das Projekt habe sich nach etwa 8 Monaten bezahlt gemacht. Ihr IT-Leiter möchte sich auf diese Zahl verlassen.

Wie belastbar sind diese 8 Monate, wenn Sie sich Ihre eigenen Kostentabellen dazu ansehen?

## Jonas (Testantwort)

Investition geteilt durch die Einsparung im Monat, also 2.558 € durch 319 €. Das sind ungefähr 8 Monate.

## KI

**Kurz-Feedback:** Die Division stimmt, aber Sie haben den Rechenweg wiederholt und nicht beurteilt, ob die Zahl trägt.

**Nachfrage zu Frage 2**

Bleiben wir bei den 319 € im Monat, die Sie als Einsparung einsetzen. Direkt vor der Amortisationsrechnung steht in Ihrer Dokumentation Tabelle 7.

Was bedeutet der Inhalt dieser Tabelle für Ihre 319 €?

## Jonas (Testantwort)

Da stehen die laufenden Kosten drin, 794 € im Jahr. Die habe ich vergessen abzuziehen. Das sind ungefähr 66 € im Monat, also bleiben etwa 253 € übrig und es dauert dann gut 10 Monate.

## KI

**Kurz-Feedback:** Richtig erkannt und richtig gerechnet, und Sie haben Ihre eigene Zahl ohne Umwege korrigiert; das hätte ich gern schon bei der ersten Antwort gehört.

**Frage 3**

Zurück zur Abnahme. In Kapitel 7.1 schreiben Sie, alle 27 Systeme seien in der Übersicht zu sehen gewesen. Ihr Projektziel und die Systemliste in Anlage A5 nennen 29 Systeme, und Test T07 meldet „alle Systeme vorhanden“.

Wie erklären Sie dem Ausschuss diesen Unterschied?

## Jonas (Testantwort)

Es sind 29. Zwei Hosts, neun virtuelle Server, eine Firewall, sechs Switches, acht Access Points, ein NAS und zwei USV. Die 27 ist ein Schreibfehler von mir, wahrscheinlich habe ich die beiden USV nicht mitgezählt.

## KI

**Kurz-Feedback:** Die Aufzählung stimmt und deckt sich mit Anlage A5; die Vermutung zu den USV-Anlagen sollten Sie im echten Gespräch klar als Vermutung stehen lassen, so wie eben.

**Frage 4**

Jetzt zur Sicherheit. Anforderung A7 verlangt, dass die Abfrage der Systeme verschlüsselt erfolgt. In Test T06 haben Sie den Verkehr mit `tcpdump` mitgeschnitten, das Ergebnis lautet „keine lesbaren Zugangsdaten“.

Inwieweit belegt dieses Ergebnis, dass A7 für alle Ihre Systeme erfüllt ist?

## Jonas (Testantwort)

Wir benutzen SNMPv3, das ist einfach die neuere Version und deshalb sicher.

## KI

**Kurz-Feedback:** „Neuer“ ist noch keine Begründung für „sicher“, und die Frage nach der Aussagekraft von T06 ist offen geblieben.

**Nachfrage zu Frage 4**

Bleiben wir bei Ihrem Satz, SNMPv3 sei sicher, weil es die neuere Version ist. In Anlage A3 steht Ihr Testbefehl mit `snmpwalk`, darin die Optionen `-l authPriv`, `-a SHA` und `-x AES`.

Was bewirken diese drei Angaben jeweils für die Abfrage?

## Jonas (Testantwort)

Bei v3 hat man Benutzer und kann Authentifizierung und Verschlüsselung einschalten. Bei uns ist SHA und AES eingestellt. Im Test habe ich nur einen Switch und einen Server mitgeschnitten, nicht alle Systeme.

## KI

**Kurz-Feedback:** Deutlich besser, und die Grenze Ihres Tests nennen Sie von sich aus; was SHA und was AES jeweils leistet, haben Sie aber noch nicht getrennt erklärt.

**Zweite Nachfrage zu Frage 4**

Angenommen, einer der Switches, die Sie nicht mitgeschnitten haben, steht versehentlich auf `authNoPriv` statt auf `authPriv`. Die Abfrage durch Checkmk ist dort genauso eingestellt und läuft fehlerfrei.

Was würde Ihr Test T06 mit dem Kriterium „keine lesbaren Zugangsdaten“ an diesem Switch ergeben, und warum?

## Jonas (Testantwort)

Der Test wäre trotzdem bestanden, weil das Kennwort auch bei authNoPriv nicht im Klartext übertragen wird. Die abgefragten Werte könnte man aber mitlesen. Mein Kriterium war also zu ungenau.

## KI

**Kurz-Feedback:** Sehr gut: fachlich richtig, sauber zwischen Kennwort und Messwerten getrennt und die Schwäche des eigenen Kriteriums klar benannt.

**Frage 5**

Kommen wir zu einer Entscheidung im Konzept. In Kapitel 4.3 begründen Sie den eigenen Mini-Server MON01 damit, dass eine virtuelle Maschine zusammen mit dem Hyper-V-Host ausfallen würde und dann keine Meldung käme. Dafür haben Sie 1.140 € ausgegeben.

Was passiert in Ihrer Lösung, wenn MON01 selbst nachts ausfällt?

## Jonas (Testantwort)

Auswertung

## KI

Ich lese kurz den Notenschlüssel nach und trage die neuen Fakten in Ihre Projektakte ein.

## KI

# Auswertung Fachgespräch-Simulation

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

Bewertet sind die vier beantworteten Hauptfragen, jeweils mit dem Stand nach den Nachfragen. Frage 5 blieb offen und zählt nicht mit. Mit 6 bis 8 Hauptfragen wäre das Bild breiter.

| # | Frage (kurz) | Fach | Argumentation | Stufe | Punkte (0–100) | Was gut war | Was fehlte |
|---|---|---|---|---|---|---|---|
| 1 | Nachweis für A5 (SMS) | 2 | 2 | 2 | 76 | Lücke offen zugegeben, drei plausible Fehlerquellen, sinnvoller erster Prüfschritt | Weg nach Checkmk (`smstools`, SIM-Karte); wie Sie den Test nachholen |
| 2 | Belastbarkeit der 8 Monate | 2 | 2 | 2 (zuerst 1) | 76 | Fehler erkannt und richtig auf gut 10 Monate korrigiert | Zuerst nur Rechenweg wiederholt; kein Hinweis, dass die 5,5 h geschätzt sind |
| 3 | 27 oder 29 Systeme | 3 | 3 | 3 | 92 | Vollständig aus dem Kopf aufgezählt, Fehler klar eingeräumt | Verweis auf T07 als Beleg |
| 4 | Aussagekraft von T06 für A7 | 2 | 2 | 2 (zuerst 0) | 74 | Schwäche des Kriteriums richtig hergeleitet, Stichprobe selbst genannt | „Neuer, deshalb sicher“ trägt nicht; SHA und AES nicht getrennt erklärt; zwei Nachfragen nötig |

**Unverbindliche Übungseinschätzung:** Gesamt 79,5 von 100 Punkten, das entspräche der Note **befriedigend** nach dem 100-Punkte-Schlüssel (L-PO § 24). Das ist keine Prognose und keine Aussage über das Bestehen: Das echte Fachgespräch bewertet der Ausschuss zusammen mit der Präsentation, im Merkblatt ohne eigene Punkte (L-111).

**Muster:** Bei den Fragen 2 und 4 war Ihre erste Antwort deutlich schwächer als die letzte. Das Wissen ist da, es kommt aber erst auf Nachfrage.

## Wissenslücken

**SNMPv3-Sicherheitsstufen**
- SNMPv3 ist nicht automatisch verschlüsselt, es kennt drei Stufen. `noAuthNoPriv` prüft nur den Benutzernamen. `authNoPriv` prüft Absender und Unverändertheit der Nachricht, `authPriv` verschlüsselt zusätzlich den Inhalt.
- Bei Ihnen steht SHA für die Authentifizierung und AES für die Verschlüsselung.
- Ihre Windows-Server laufen nicht über SNMP, sondern über den Agenten mit TLS. A7 braucht deshalb für beide Wege einen Nachweis.
- **Übung:** Erklären Sie die drei Stufen in einer Minute frei. Formulieren Sie T06 neu, zum Beispiel: „Im Mitschnitt sind weder Zugangsdaten noch Messwerte lesbar, geprüft je Gerätegruppe, Einstellung `authPriv` an jedem Gerät kontrolliert.“

**Einrichtung und Nachweis**
- Eine eingerichtete Regel zeigt die Absicht, erst ein Test von Anfang bis Ende zeigt die Wirkung.
- Der Weg der SMS lautet: Zustand erkannt, Regel greift, Checkmk übergibt an `smstools`, das Modem sendet, das Mobilfunknetz stellt zu, das Handy empfängt. Jede Station kann ausfallen.
- **Übung:** Schreiben Sie den fehlenden Testfall T08 mit erwartetem Ergebnis und Zeitmessung. Führen Sie ihn nach Absprache mit dem IT-Leiter wirklich durch.

**Amortisation mit laufenden Kosten**
- Maßgeblich ist die Einsparung nach Abzug der laufenden Kosten: 319,00 € − 66,18 € = 252,82 € im Monat. 2.558 € ÷ 252,82 € ergibt rund 10,1 Monate.
- Die 5,5 Stunden sind geschätzt. Der Ausschuss kann fragen, was bei halber Einsparung passiert: 159,50 € − 66,18 € = 93,32 €, also gut 27 Monate.
- **Übung:** Rechnen Sie beide Fälle einmal ohne Vorlage.

**Offene Frage 5: Ausfall von MON01**
- Fällt MON01 aus, kommt weder E-Mail noch SMS, und nach Ihrer Dokumentation bemerkt das niemand automatisch. RAID 1 und USV schützen nur vor Plattendefekt und Stromausfall.
- Mögliche Ergänzung: Ein zweites, unabhängiges System prüft MON01 regelmäßig und meldet sich, wenn er nicht antwortet.
- **Übung:** Bereiten Sie dazu eine Antwort mit Grund, Grenze und Verbesserung vor.

## Widersprüche zur eigenen Dokumentation

- **A5:** Kapitel 7.1 nennt alle Anforderungen erfüllt. In den Testergebnissen (Tabelle 11) und im Abnahmeprotokoll (Anlage A4) fehlt A5 aber ganz.
- **Amortisation:** Kapitel 3.2.2 nennt 8 Monate ohne laufende Kosten. Der 5-Jahres-Vergleich in Kapitel 4.2 rechnet sie dagegen mit ein.
- **Systemzahl:** Kapitel 7.1 nennt 27 statt 29 Systeme.
- **T06:** Dass nur ein Switch und ein Server mitgeschnitten wurden, steht weder in Tabelle 11 noch in Anlage A1.

Ist die Dokumentation noch nicht abgegeben, korrigieren Sie diese Stellen. Ist sie abgegeben, bereiten Sie zu jeder einen ehrlichen Satz mit der richtigen Angabe vor.

## Tipps für das echte Gespräch

- **Erst das Urteil, dann der Grund, dann die Grenze.** Bei Frage 2 etwa: „Die 8 Monate sind zu optimistisch, weil die laufenden Kosten fehlen. Richtig sind gut 10, und die Einsparung ist geschätzt.“
- **Genau auf die Frage hören.** „Wie belastbar“ verlangt eine Bewertung, keinen Rechenweg.
- **Fehler weiter so offen zugeben** wie bei A5 und den 27 Systemen. Hängen Sie gleich an, was Sie jetzt tun würden.

## Projektakte und nächster Schritt

Ihre `projektakte.md` konnte ich nicht ergänzen, die Schreibfreigabe fehlt. Bitte übernehmen Sie unter „Offene Punkte“, Status ANGABE:

- [ ] T06: nur ein Switch und ein Server mitgeschnitten; Kriterium weist die Verschlüsselung der Werte nicht nach
- [ ] Kapitel 7.1: „27 Systeme“ ist ein Schreibfehler, richtig sind 29
- [ ] Kapitel 3.2.2: laufende Kosten nicht abgezogen, richtig sind gut 10 Monate

**Zuerst** sollten Sie den SMS-Test nachholen, denn A5 ist eine Muss-Anforderung ohne Nachweis. Danach lohnt sich eine zweite Runde, die mit Frage 5 beginnt.
