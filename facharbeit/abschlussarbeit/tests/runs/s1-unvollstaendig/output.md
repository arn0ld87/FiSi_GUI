Hey, kurz vorweg: Die 12 Seiten schreibe ich dir nicht komplett fertig hin, aber bis Ende November ist das gut machbar, und ich helfe dir dabei richtig.

**Warum nicht komplett?** Eine Facharbeit wird benotet, und du musst jede Zeile erklären können. Ein Docker-Text ohne deinen eigenen Aufbau müsste außerdem Versuche, Messwerte und Screenshots erfinden. Das fliegt spätestens bei der Nachfrage auf und ist als falsche Eigenständigkeitserklärung riskant. Ich mache stattdessen Folgendes:

- Ich finde mit dir eine Leitfrage, die du in der Zeit praktisch testen kannst.
- Ich baue Gliederung, Seitenbudget und Wochenplan.
- Ich gebe dir zu jedem Kapitel ein Stichpunktgerüst mit Leitfragen. Du schreibst, ich überarbeite und erkläre meine Änderungen. Das geht schneller und ist sauberer, als wenn ich von null schreibe.
- Wenn du lieber einen Formulierungsvorschlag willst, bekommst du ihn, aber nur auf Basis deiner echten Notizen, Configs und Logs. Offene Begründungen markiere ich als `[[OFFEN: …]]`. Dazu kommt ein Vorschlag, wie du die KI-Hilfe kennzeichnest.
- Ich prüfe Compose-Dateien, Befehle und Quellen fachlich und stelle dir am Ende Prüferfragen zu jedem Abschnitt.

**Was ich schon weiß** (steht in `projektakte.md`, die ich für dich angelegt habe): Facharbeit, Thema "irgendwas mit Docker", Abgabe Ende November (heute ist der 23.10.2026, es bleiben also gut fünf Wochen), ca. 12 Seiten. Ich gehe vorläufig von einer schulischen Facharbeit aus (Art A). Das muss du mir bestätigen.

## Meine Fragen an dich (die wichtigsten zuerst)

1. **Was für eine Arbeit ist das?** Schulische Facharbeit an der Berufsschule (FISI, Ausbildung oder Umschulung; welches Lernfeld?) oder das IHK-Abschlussprojekt? Das ändert alles: Eine IHK-Projektarbeit braucht einen echten betrieblichen Auftrag, Antrag und Stundenrahmen. Eine schulische Facharbeit beantwortet eine Leitfrage.
2. **Was gibt die Lehrkraft vor?** Ist das Thema frei oder vorgegeben? Ist die Leitfrage abzusprechen? Sind die 12 Seiten verbindlich, und was zählt dazu (ohne Deckblatt, Verzeichnisse, Anhang?)? Gibt es Formatvorlage, Zitierweise und Eigenständigkeitserklärung? Welche Regeln gelten für KI-Nutzung? Die Vorgaben deiner Schule gehen allem hier vor.
3. **Wann genau ist Abgabe?** Der 30.11. ist ein Montag. Ist das gemeint oder früher, zum Beispiel Freitag, der 27.11.? Wie wird abgegeben (digital, gedruckt)?
4. **Was kannst du praktisch machen?** Auf welchem System läuft bei dir Docker (Laptop, Heimserver, Proxmox-VM, Betrieb), mit welchem Betriebssystem und welcher Docker-Version? Wie viel Erfahrung hast du, und hast du schon etwas laufen? Wie viele Stunden pro Woche hast du?
5. **Was interessiert dich?** Zum Beispiel Sicherheit/Härtung, Netzwerk (Bridge, Overlay, Reverse Proxy), Compose-Stack, Backup von Volumes, Monitoring, Docker gegen VM. Was nutzt du im Betrieb oder zu Hause tatsächlich?
6. **Gibt es schon Material?** Notizen, einen Entwurf, eine Gliederung, Configs oder Logs? Dann sag es, ich fange dann dort an.

## Vorläufiges Raster (nur Entwurf, noch ohne Thema)

Es folgt der Aufbau der Facharbeit-Vorlage. Die Seitenzahlen sind meine Schätzung und nicht verbindlich.

| Kapitel | Inhalt | Seiten (ca.) |
|---|---|---|
| 1 Einleitung | Ausgangslage, Leitfrage, Vorgehen | 1,5 |
| 2 Fachliche Grundlagen | nur was die Leitfrage braucht (Container vs. VM, Images/Layer, Netzwerk, Volumes) | 3 |
| 3 Praxisteil | Testaufbau mit Versionen, Durchführung | 2,5 |
| 4 Technische Umsetzung | Configs, Entscheidungen mit Begründung | 2 |
| 5 Auswertung | Ergebnisse getrennt von Interpretation | 2 |
| 6 Fazit und Ausblick | Leitfrage beantworten, Grenzen nennen | 1 |
| Summe | | 12 |

Ein Docker-Thema ist erst dann eine Facharbeit, wenn es eine Frage beantwortet. Nur "Was ist Docker?" reicht nicht. Muster für Leitfragen:

- "Eignet sich X für Y unter Bedingung Z?"
- "Welche Auswirkungen hat A auf B im Testaufbau C?"
- "Wie lässt sich D mit den Mitteln E absichern?"

Konkrete Vorschläge mache ich dir, sobald ich deine Antworten zu Frage 4 und 5 habe. Sie müssen zu deiner Umgebung passen und lassen sich nicht ohne Kontext sinnvoll vorgeben.

## Grober Wochenplan (vorläufig, bis du den Abgabetermin bestätigst)

Der Praxisteil kommt vor dem Schreiben, weil Messen und Testen die meiste Zeit frisst.

| Zeitraum | Ziel |
|---|---|
| KW 44 (26.10.) | Thema und Leitfrage mit Lehrkraft abstimmen, Testaufbau planen, Messplan festlegen |
| KW 45 (2.11.) | Testumgebung aufbauen, erste Läufe, Notizen und Logs sichern |
| KW 46 (9.11.) | Durchführung abschließen, Ergebnisse sammeln. Parallel Kapitel 1 und 2 als Gerüst |
| KW 47 (16.11.) | Kapitel 3 bis 5 schreiben, ich überarbeite und prüfe fachlich |
| KW 48 (23.11.) | Fazit, Quellen- und Formatprüfung, Prüferfragen durchgehen, Puffer |
| Abgabe | Ende November laut deiner Antwort zu Frage 3 |

Sag mir deine Antworten zu den sechs Fragen. Wenn du nur zwei beantwortest, nimm die Fragen 1 und 2, dann kann ich den Rest vorläufig mit Platzhaltern weiterbauen.

*Hinweis: Ich habe keine Vorgaben deiner Schule und keine aktuellen Vorgaben der IHK geprüft. Alles oben ist ein Vorschlag, bis du mir die Regeln deiner Lehrkraft nennst.*
