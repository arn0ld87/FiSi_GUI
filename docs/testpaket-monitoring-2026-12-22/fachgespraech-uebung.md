# Fachgespräch – Prüferfragen und Musterantworten

> Testfall, frei erfunden. Fragen und Antworten sind mit KI erstellt. Die Antworten sind bewusst auf Azubi-Niveau: brauchbar, aber nicht perfekt.
>
> Diese Datei liegt absichtlich **außerhalb** von `projekt/`, damit die KI in der App die Antworten nicht vorher lesen kann.

So benutzt Du sie: Fachgespräch in der App starten, die Fragen der App mit der passenden Antwort von unten beantworten und schauen, ob die App die **Schwachstelle** bemerkt und nachfragt.

## A Fragen zum Projekt

**1. Beschreiben Sie Ihr Projekt in zwei Minuten.**
Antwort: Bei uns gab es keine Überwachung der Server und Netzwerkgeräte. Im November ist deshalb die ERP-Platte vollgelaufen und der Versand stand 3,5 Stunden. Ich habe drei Programme verglichen, Checkmk Raw auf einem eigenen Mini-Server installiert und 29 Systeme eingebunden. Bei Problemen kommt eine E-Mail und bei wichtigen Systemen auch eine SMS.
Schwachstelle: keine.

**2. Warum haben Sie sich für Checkmk entschieden und nicht für PRTG?**
Antwort: PRTG war einfacher zu bedienen, hätte aber laut Angebot 1.900 € im Jahr gekostet. Unsere Grenze waren 500 €. In der Nutzwertanalyse hatte Checkmk 8,15 Punkte und PRTG 7,35.
Schwachstelle: Rückfrage möglich, wer die Gewichtung festgelegt hat und ob das Ergebnis bei anderer Gewichtung kippt.

**3. Warum ein eigener Server und keine virtuelle Maschine?**
Antwort: Wenn der Hyper-V-Host ausfällt, wäre die Überwachung sonst auch weg und es käme keine Meldung.
Schwachstelle: Was passiert, wenn MON01 selbst ausfällt? Darauf hat Jonas keine Lösung eingeplant.

**4. Wie viele Systeme überwachen Sie genau?**
Antwort: 29. Zwei Hosts, neun virtuelle Server, eine Firewall, sechs Switches, acht Access Points, ein NAS und zwei USV.
Schwachstelle: In Kapitel 7.1 stehen 27. Die App sollte den Widerspruch ansprechen.

**5. Wie haben Sie die Amortisation berechnet?**
Antwort: Investition geteilt durch die Einsparung im Monat, also 2.558 € durch 319 €. Das sind ungefähr 8 Monate.
Schwachstelle: Die laufenden Kosten von 66,18 € im Monat fehlen. Richtig sind 10,12 Monate.

**6. Wie haben Sie den SMS-Alarm getestet?**
Antwort: Das Modem hat sich im Netz angemeldet und die Regel ist eingerichtet. Einen eigenen Testfall habe ich dafür nicht gemacht, das ist mir durchgerutscht.
Schwachstelle: Muss-Anforderung A5 ohne Nachweis, trotzdem steht in der Abnahme „alle Anforderungen erfüllt“.

**7. Woher kommen die 79 % weniger Aufwand?**
Antwort: Vorher waren es 7 Stunden im Monat, nachher schätzen wir 1,5 Stunden.
Schwachstelle: Geschätzt und nicht gemessen, in der Doku klingt es wie ein Ergebnis.

**8. Was würden Sie beim nächsten Mal anders machen?**
Antwort: Ich würde die Firmware-Stände schon bei der Ist-Analyse aufschreiben. Dann hätte ich früher gemerkt, dass zwei Switches kein AES können.
Schwachstelle: keine.

## B Fachfragen

**9. Was ist der Unterschied zwischen SNMPv2c und SNMPv3?**
Antwort: Bei v2c gibt es nur einen Community-String und der geht im Klartext durchs Netz. Bei v3 hat man Benutzer und kann Authentifizierung und Verschlüsselung einschalten.
Schwachstelle: Die drei Stufen noAuthNoPriv, authNoPriv und authPriv fehlen.

**10. Was ist der Unterschied zwischen Polling und einem SNMP-Trap?**
Antwort: Beim Polling fragt der Server regelmäßig nach. Beim Trap meldet sich das Gerät von selbst. Wir benutzen Polling.
Schwachstelle: Dass Traps über UDP verloren gehen können und auf Port 162 ankommen, fehlt.

**11. Ihr Test T03 dauerte zuerst 8 Minuten. Warum?**
Antwort: Ich hatte 5 Versuche mit 2 Minuten Abstand eingestellt. Bis der letzte Versuch durch war, waren 8 Minuten vorbei. Jetzt sind es 2 Versuche mit 1 Minute Abstand.
Schwachstelle: Nachteil der kürzeren Zeit (mehr Fehlalarme) wird nicht genannt.

**12. Ersetzt RAID 1 im Mini-Server eine Datensicherung?**
Antwort: Nein. RAID hilft nur, wenn eine Platte kaputtgeht. Wenn ich etwas lösche, ist es auf beiden weg. Deshalb gibt es jede Nacht eine Sicherung auf das NAS.
Schwachstelle: Ob das Zurückspielen getestet wurde, bleibt offen.

**13. Welche Daten erfasst die Überwachung, und ist das datenschutzrechtlich ein Problem?**
Antwort: Nur technische Werte wie Plattenplatz und Erreichbarkeit. Clients sind nicht dabei, deshalb kann man das Verhalten der Mitarbeiter nicht auswerten.
Schwachstelle: Die Konten der drei IT-Mitarbeiter und deren Protokolle sind trotzdem personenbezogen.

**14. Was bedeutet Port 6556 und wer darf darauf zugreifen?**
Antwort: Darauf antwortet der Checkmk-Agent. In der Windows-Firewall ist nur die Adresse vom Überwachungsserver erlaubt.
Schwachstelle: keine.

## C Bewusst schwache Antworten

Zum Prüfen, ob die App auch schlechte Antworten erkennt.

| Frage | Schwache Antwort | Erwartete Reaktion |
|---|---|---|
| Warum Checkmk? | „Das kannte ich schon und es ist halt gut.“ | verlangt Kriterien und Alternativen |
| Was macht SNMPv3 sicherer? | „Das ist einfach die neuere Version.“ | verlangt Authentifizierung und Verschlüsselung |
| Was passiert, wenn MON01 ausfällt? | „Das kann nicht passieren, der hängt an der USV.“ | widerspricht: Hardwarefehler, Dienstabsturz, Netzausfall |
