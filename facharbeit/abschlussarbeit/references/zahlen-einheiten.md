# Zahlen und Einheiten

Schreibweise für Messwerte, Kapazitäten, Zeiten und Beträge. Gibt Schule oder IHK etwas anderes vor, gilt deren Vorgabe; die Zeilen mit „Konvention“ sind übliche deutsche Schreibweise, keine verifizierte Prüfungsvorgabe.

## Angeben

- **Einheit immer dabei.** „47 min“, nie eine nackte Zahl.
- **Was die Zahl ist.** Einzelwert, Mittelwert, Median oder Maximum, mit Anzahl der Läufe: „Mittel aus 5 Läufen: 94 MB/s“.
- **Messbedingungen.** Werkzeug mit Version, Dauer, Wiederholungen, Last, Datum; der Nachweis liegt im Anhang.
- **Bezugsmenge.** „410 GB auf 3 VMs“, „12 von 14 Geräten“.
- **Relativ oder absolut.** Auslastung von 60 % auf 75 %: plus 15 Prozentpunkte, relativ plus 25 %. Nicht mischen.
- **Null, nicht gemessen, nicht anwendbar** sehen verschieden aus: „0“, „n. g.“, „–“. Unter der Messgrenze „< 1 ms“ statt „0 ms“.

## Rechnen und Runden

- Mit vollen Werten rechnen, erst das Ergebnis runden.
- So viele Stellen, wie die Messung hergibt: Fünf Läufe zwischen 92 und 96 MB/s ergeben „94 MB/s“, nicht „93,84 MB/s“.
- Beträge mit zwei Nachkommastellen, Netto oder Brutto und Preisstand genannt.
- Prozentwerte müssen sich aus den genannten Rohwerten nachrechnen lassen.
- Größenordnung prüfen: 1 Gbit/s sind brutto etwa 125 MB/s; 500 GB brauchen darüber mindestens rund 67 Minuten. Ein Wert, der das unterschreitet, ist ein Messfehler oder ein Tippfehler.

## Schreibweise (Konvention)

- Leerzeichen zwischen Zahl und Einheit: „16 GB“, „75 %“, „2,5 h“.
- Dezimalkomma: „0,5 s“, „14,02 €“. In Befehlen, Konfigurationen und Skriptausgaben bleibt die Schreibweise des Systems.
- Tausender einheitlich gliedern: „3.710,00 €“ oder „3 710,00 €“, ein System im ganzen Dokument.
- **GB und GiB.** GB = 10⁹ Byte, GiB = 2³⁰ Byte. Eine Platte mit 1 TB zeigt das Betriebssystem als etwa 931 GiB an. Sagen, welche Einheit gemeint ist, und dabei bleiben.
- **Bit und Byte.** Kleines b = Bit, großes B = Byte. Netz in Mbit/s, Speicher in MB/s; 1000 Mbit/s = 125 MB/s.
- Zeit: „47 min“, „1 h 52 min“, Datum „14.03.2026“.

## Über das Dokument hinweg

Derselbe Wert steht in Text, Tabelle, Abbildung, Fazit und Präsentation gleich, mit derselben Einheit und Rundung. `check_doc.py` rechnet Summenzeilen nach; den Abgleich zwischen Kapiteln leistet das Review.
