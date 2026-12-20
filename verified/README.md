# Bewiesene Rechnungen

In diesem Ordner stehen Rechnungen aus `wirtschaftlichkeit.py` ein zweites Mal, geschrieben in [Rattle](https://github.com/anthropics/rattle) und **mathematisch bewiesen**. Ein Computer hat geprüft, dass der Code für jede Eingabe das tut, was die Spezifikation sagt. Das ist mehr als ein Test, denn ein Test prüft nur die Fälle, an die jemand gedacht hat.

Die bewiesene Version ersetzt den Python-Code nicht. Rattle läuft nur unter Linux auf x86-64, FiSi GUI läuft dagegen im Browser, als Desktop-App und auf dem iPhone. Deshalb dient die bewiesene Version als Prüfinstanz: Ein Differenztest gibt Python und Rattle dieselben Eingaben, und jede Abweichung lässt die CI fehlschlagen.

> [!NOTE]
> Rattle ist eine Forschungsvorschau von Anthropic, wird nicht gewartet und ist nicht für den produktiven Einsatz gedacht. Hier dient es nur als Prüfwerkzeug neben dem eigentlichen Programm.

## Was bewiesen ist

| Rechnung | Was der Beweis zeigt |
| --- | --- |
| Amortisation (`amort/src/lib.rt`) | Liegt die Einsparung über den laufenden Kosten, ist das Ergebnis die **kleinste** Zahl von Perioden, deren Netto-Einsparung die Investition deckt. Andernfalls gibt es keine Amortisation. Zusätzlich ist bewiesen, dass die Rechnung keinen Überlauf hat. |

Gerechnet wird in ganzen Cent, ohne Gleitkomma. Die Spezifikation beschreibt nur, welche Eigenschaft das Ergebnis haben muss, und schreibt keine Formel vor. Zur Gegenprobe habe ich absichtlich zwei Fehler eingebaut, nämlich einmal abgerundet und einmal immer aufgerundet. Beide hat der Beweis abgelehnt.

Nicht bewiesen sind die übrigen Rechnungen (Projektkosten, Nutzwertanalyse, TCO, Strom), das Lesen deutscher Zahlen und die Ausgabe. Für sie gelten weiter die normalen Tests in `facharbeit/abschlussarbeit/tests`.

## Was der Beweis gefunden hat

Python rechnete die Amortisation mit `math.ceil(investition / netto)` in Gleitkomma. Fiel die Amortisation genau auf eine Periodengrenze, kam oft eine Periode zu viel heraus:

```
Investition 439,10 €, Einsparung 188,90 €, laufend 144,99 €
genau:  439,10 / 43,91 = 10                  → ab Monat 10 positiv
vorher: 10.000000000000002, aufgerundet 11   → ab Monat 11 positiv
```

Im Differenztest war jeder vierte Fall dieser Art betroffen. `cmd_amort` rechnet jetzt exakt mit `fractions.Fraction`. Seitdem gibt es in jeweils 50.000 Zufallsfällen keine Abweichung mehr. Dabei ist auch das „-0,00 €“ verschwunden, das beim Break-even in der Tabelle stand.

## Selbst prüfen

Du brauchst Linux auf x86-64 mit AVX2, [Bazelisk](https://github.com/bazelbuild/bazelisk) und daneben einen Klon von Rattle auf Commit `3237c1496`. In dessen `rattle/build/rattle` legst du den Compiler. Wie die CI ihn holt, steht in [`.github/workflows/verified.yml`](../.github/workflows/verified.yml).

```
~/src/FiSi_GUI       dieses Repository
~/src/rattle         git clone https://github.com/anthropics/rattle
```

```bash
cd verified
bazel build //...      # prüft alle Beweise; der erste Lauf dauert rund 10 Minuten
python3 tests/differenz_amort.py --rattle bazel-bin/amort_cli/amort_cli --faelle 50000
```

Ist der Build ohne Fehler durchgelaufen, sind die Beweise geprüft. Ein Beweis, der nicht aufgeht, bricht den Build ab.

## Aufbau

| Pfad | Inhalt |
| --- | --- |
| `amort/src/lib.rt` | Code und Vertrag (`requires`/`ensures`) |
| `amort/proofs/Lib.antt` | Beweis; die Standardtaktik schließt alle Ziele |
| `amort_cli/` | Hülle für den Differenztest: liest Cent von stdin, ruft die bewiesene Funktion. Bewiesen ist hier nur Speichersicherheit. |
| `tests/differenz_amort.py` | Differenztest gegen `cmd_amort` aus `wirtschaftlichkeit.py` |
