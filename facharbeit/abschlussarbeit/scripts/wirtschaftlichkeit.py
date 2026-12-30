#!/usr/bin/env python3
"""Wirtschaftlichkeitsrechnungen für FISI-Projekte nachrechnen.

Unterbefehle:
  amort  --investition 4200 --einsparung 350 [--laufend 40] [--periode Monat]
         Statische Amortisation: Investition / (Einsparung - laufende Zusatzkosten)
  kosten --posten "Prüfling:40h*15" "Fachgespräche:4h*55" "Hardware:1890"
         Projektkosten aus Posten (Stunden*Satz, Menge*Preis oder Betrag)
  nwa    datei.csv
         Nutzwertanalyse. CSV: Kriterium;Gewicht;Alternative1;Alternative2;...
         Gewicht in % (Summe 100, "30" oder "30 %"), Punkte je Alternative.
         --skala 1-10 legt die zulässige Punkteskala fest (Standard 1-10).
  tco    --jahre 5 --alt "A:einmalig=5000,jaehrlich=1200" --alt "B:einmalig=0,jaehrlich=2400,50"
         Gesamtkosten über Zeitraum je Alternative.
  strom  --watt 180 [--stunden 8760] --preis 0.32
         Jährliche Stromkosten.

Zahlen in deutscher Schreibweise: 1.890 und 1.890,50 sind Tausender, 14,02 und 14.02 Dezimalzahlen.

EXIT-CODES: 0 gerechnet · 2 Eingabefehler (Datei fehlt, Zahl nicht lesbar, Zelle fehlt) – dann
wurde nichts berechnet.

Gerundet wird kaufmännisch (1,005 wird 1,01). Beträge werden je Zeile auf Cent gerundet und dann addiert,
damit die angezeigten Zeilen in der Summe aufgehen. Negative Eingaben werden abgewiesen.

Alle Ergebnisse sind nur so gut wie die Annahmen – Quellen der Werte im Dokument angeben.
"""
from __future__ import annotations

import argparse
import csv
from decimal import Decimal
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _bericht import regelstand_zeile  # noqa: E402
from _markdown import LoadError, pruefe_grenze, zahl  # noqa: E402


def genau(x: float | Fraction) -> Fraction:
    """Der Dezimalwert, wie er eingegeben wurde: 0.1 wird 1/10, nicht der nächste Binärbruch.

    repr() liefert die kürzeste Dezimalzahl, die zum float zurückführt; das ist bei Beträgen mit
    bis zu 15 Stellen genau die Eingabe.
    """
    return x if isinstance(x, Fraction) else Fraction(repr(x))


def gerundet(x: float | Fraction, stellen: int = 2) -> Fraction:
    """Kaufmännisch gerundet, die Hälfte also vom Nullpunkt weg: 1,005 -> 1,01."""
    x = genau(x)
    ganz = math.floor(abs(x) * 10 ** stellen + Fraction(1, 2))
    return Fraction(ganz if x >= 0 else -ganz, 10 ** stellen)


def deutsch(x: float | Fraction, stellen: int) -> str:
    """Zahl in deutscher Schreibweise, kaufmännisch gerundet: 1.576,8 statt 1,576.8."""
    r = gerundet(x, stellen)
    ganz, rest = divmod(int(abs(r) * 10 ** stellen), 10 ** stellen)
    text = f"{ganz:,}".replace(",", ".") + (f",{rest:0{stellen}d}" if stellen else "")
    return f"-{text}" if r < 0 else text


def gz(x: float) -> str:
    """Zahl ohne feste Nachkommastellen, mit Dezimalkomma: 12.5 -> 12,5; 40.0 -> 40."""
    return f"{x:g}".replace(".", ",")


def preis(x: float) -> str:
    """Preis mit mindestens zwei Nachkommastellen, weitere nur wenn eingegeben: 0.3 -> 0,30; 0.325 -> 0,325."""
    stellen = max(2, -Decimal(repr(x)).normalize().as_tuple().exponent)
    return deutsch(x, stellen)


def eur(x: float | Fraction) -> str:
    return f"{deutsch(x, 2)} €"


class Eingabefehler(Exception):
    """Eingabe nicht verwertbar (Exit-Code 2)."""


def num(s: str) -> float:
    """Zahl nach derselben Regel wie die Prüfskripte; Unlesbares bricht hier ab."""
    roh = s.strip().rstrip("€%").strip()
    # Nur eine Zahl: „3*90“ oder „12 Stück“ dürfen nicht still zu 390 oder 12 werden.
    x = zahl(roh) if re.fullmatch(r"-?[\d., \u00a0\u202f]+", roh) else None
    if x is None or not math.isfinite(x):
        raise Eingabefehler(f"„{s.strip()}“ ist keine lesbare Zahl.")
    return x


def arg_zahl(s: str) -> float:
    """Zahl als Kommandozeilenwert: dieselbe Schreibweise wie in Posten und CSV (14,02 und 1.890,50)."""
    try:
        return num(s)
    except Eingabefehler as e:
        raise argparse.ArgumentTypeError(str(e)) from None


MAX_PERIODEN = 1000   # darüber nur die Dauer, keine Tabelle


def nicht_negativ(**werte: float) -> None:
    for name, x in werte.items():
        if x < 0:
            raise Eingabefehler(f"{name} darf nicht negativ sein (ist {gz(x)}).")


def cmd_amort(a):
    nicht_negativ(Investition=a.investition, Einsparung=a.einsparung, **{"Laufende Kosten": a.laufend})
    # Exakt rechnen: Mit float ergibt z. B. 439,10 / (188,90 - 144,99) = 10.000000000000002 und
    # ceil() damit Monat 11 statt 10. Die Regel „kleinste Periode, deren Netto-Einsparung die
    # Investition deckt“ ist in verified/amort bewiesen; verified/tests vergleicht beide.
    netto_genau = genau(a.einsparung) - genau(a.laufend)
    netto = float(netto_genau)
    print(f"Investition: {eur(a.investition)}")
    print(f"Einsparung je {a.periode}: {eur(a.einsparung)}; zusätzliche laufende Kosten: {eur(a.laufend)}")
    print(f"Netto-Einsparung je {a.periode}: {eur(netto_genau)}")
    if netto_genau <= 0:
        print("Keine monetäre Amortisation (Netto-Einsparung ≤ 0). Qualitative Gründe darstellen.")
        return
    t = a.investition / netto
    if not math.isfinite(t):   # z. B. Netto-Einsparung fast 0: sonst eine endlose Tabelle
        raise Eingabefehler("Die Amortisationsdauer ist nicht endlich (Investition im Verhältnis zur Netto-Einsparung "
                            "zu groß). Eingaben prüfen.")
    perioden = math.ceil(genau(a.investition) / netto_genau)
    print(f"Amortisationsdauer: {deutsch(t, 2)} {a.periode}e (Formel: {deutsch(a.investition, 2)} / "
          f"({deutsch(a.einsparung, 2)} - {deutsch(a.laufend, 2)}))")
    print(f"→ ab {a.periode} {perioden} positiv")
    if perioden > MAX_PERIODEN:
        print(f"\nHinweis: Die Dauer liegt über {MAX_PERIODEN} {a.periode}e; die Tabelle wird nicht ausgegeben.")
        return
    print(f"\n| {a.periode} | kumulierte Einsparung | Saldo |\n|---|---|---|")
    investition = genau(a.investition)
    for p in range(0, perioden + 2):   # exakt, sonst steht am Break-even „-0,00 €“
        print(f"| {p} | {eur(netto_genau * p)} | {eur(netto_genau * p - investition)} |")


def cmd_kosten(a):
    total, zeilen = Fraction(0), ["| Posten | Rechnung | Betrag |\n|---|---|---|"]
    for p in a.posten:
        if ":" not in p:
            raise Eingabefehler(f"Posten „{p}“ braucht die Form Name:Betrag, Name:Stunden h*Satz oder Name:Menge*Preis.")
        name, expr = p.split(":", 1)
        m = re.fullmatch(r"\s*([\d.,]+)\s*(h?)\s*[*x×]\s*([\d.,]+)\s*€?\s*", expr)
        if m:
            menge, rate = num(m.group(1)), num(m.group(3))
            val, calc = genau(menge) * genau(rate), f"{gz(menge)}{' h' if m.group(2) else ''} × {preis(rate)} €"
        else:
            val, calc = genau(num(expr)), "Betrag"
        if val < 0:   # vor dem Runden, sonst wird -0,001 zu 0
            raise Eingabefehler(f"Posten „{name.strip()}“ darf nicht negativ sein. Eine Gutschrift direkt vom "
                                "Betrag des Postens abziehen und im Text nennen.")
        val = gerundet(val)
        total += val
        zeilen.append(f"| {name} | {calc} | {eur(val)} |")
    print("\n".join(zeilen))
    print(f"| **Summe** | | **{eur(total)}** |")


def cmd_nwa(a):
    try:
        lo, hi = (num(x) for x in a.skala.split("-", 1))
    except (ValueError, Eingabefehler):
        raise Eingabefehler(f"--skala „{a.skala}“ braucht die Form MIN-MAX, z. B. 1-10.") from None
    if lo < 0 or hi <= lo:
        raise Eingabefehler("Die Skala braucht 0 ≤ Minimum < Maximum.")
    try:
        pruefe_grenze(Path(a.datei))
        roh = open(a.datei, "rb").read()
    except LoadError as e:
        raise Eingabefehler(str(e)) from None
    except OSError as e:
        raise Eingabefehler(f"Datei nicht lesbar: {a.datei} ({e.strerror}).") from None
    try:
        inhalt = roh.decode("utf-8-sig")
    except UnicodeDecodeError:
        inhalt = roh.decode("cp1252", errors="replace")  # CSV aus Excel unter Windows
        print("Hinweis: Datei ist nicht UTF-8 und wurde als Windows-1252 gelesen; Umlaute prüfen.")
    delim = ";" if inhalt[:2048].count(";") >= inhalt[:2048].count(",") else ","
    rows = [r for r in csv.reader(inhalt.splitlines(), delimiter=delim) if r and any(c.strip() for c in r)]
    if len(rows) < 2 or len(rows[0]) < 3:
        raise Eingabefehler("CSV braucht eine Kopfzeile Kriterium;Gewicht;Alternative … und mindestens eine Datenzeile.")
    header, data = rows[0], rows[1:]
    alts = header[2:]
    for r in data:
        if len(r) < 2 + len(alts) or any(not c.strip() for c in r[:2 + len(alts)]):
            raise Eingabefehler(f"Zeile „{r[0]}“: Es fehlt ein Wert (erwartet Gewicht und {len(alts)} Punktwerte).")
    ausserhalb = [(r[0], alts[i], num(x)) for r in data for i, x in enumerate(r[2:2 + len(alts)])
                  if not lo <= num(x) <= hi]
    for krit, alt, p in ausserhalb:
        raise Eingabefehler(f"{krit} / {alt}: {gz(p)} Punkte liegen außerhalb der Skala {gz(lo)}–{gz(hi)}.")
    for r in data:
        if num(r[1]) <= 0:
            raise Eingabefehler(f"Kriterium „{r[0]}“: Das Gewicht muss größer als 0 sein (ist {gz(num(r[1]))} %).")
    wsum = float(sum(genau(num(r[1])) for r in data))
    if abs(wsum - 100) > 0.01:
        raise Eingabefehler(f"Die Gewichte summieren auf {gz(wsum)} %, nicht auf 100 %."
                            + (" Gewichte als Prozentwerte angeben (30 statt 0,3)." if abs(wsum - 1) < 0.01 else ""))
    totals = [Fraction(0)] * len(alts)
    print("| Kriterium | Gewicht | " + " | ".join(f"{x} (P / TN)" for x in alts) + " |")
    print("|---|---|" + "---|" * len(alts))
    for r in data:
        w = num(r[1])
        cells = []
        for i, x in enumerate(r[2:2 + len(alts)]):
            p = num(x)
            tn = genau(w) * genau(p) / 100
            totals[i] += tn
            cells.append(f"{gz(p)} / {deutsch(tn, 2)}")
        print(f"| {r[0]} | {gz(w)} % | " + " | ".join(cells) + " |")
    print("| **Nutzwert** | 100 % | " + " | ".join(f"**{deutsch(t, 2)}**" for t in totals) + " |")
    best = max(range(len(alts)), key=lambda i: totals[i])
    ranked = sorted(totals, reverse=True)
    if len(ranked) > 1 and abs(ranked[0] - ranked[1]) < 1e-9:
        gleich = [alts[i] for i, t in enumerate(totals) if abs(t - ranked[0]) < 1e-9]
        print(f"\nGleichstand: {', '.join(gleich)} ({deutsch(ranked[0], 2)}) – die Analyse entscheidet nicht; Kriterien oder Gewichte prüfen.")
    else:
        print(f"\nHöchster Nutzwert: {alts[best]} ({deutsch(totals[best], 2)})")
    schwelle = 0.03 * hi  # 3 % des Skalenmaximums, bei 1–10 also 0,3
    if len(ranked) > 1 and ranked[0] - ranked[1] < schwelle:
        print(f"Hinweis: Abstand < {gz(schwelle)} – Ergebnis empfindlich gegenüber Gewichtung; Sensitivität diskutieren.")


def cmd_tco(a):
    if a.jahre <= 0:
        raise Eingabefehler(f"--jahre muss größer als 0 sein (ist {a.jahre}).")
    zeilen = [f"Betrachtungszeitraum: {a.jahre} Jahre\n\n| Alternative | einmalig | jährlich | TCO |\n|---|---|---|---|"]
    for spec in a.alt:
        if ":" not in spec:
            raise Eingabefehler(f"--alt „{spec}“ braucht die Form Name:einmalig=5000,jaehrlich=1200.")
        name, rest = spec.split(":", 1)
        vals: dict[str, str] = {}
        for kv in re.split(r",(?=[^,=]+=)", rest):  # „jaehrlich=1200,50“: Dieses Komma trennt keine Schlüssel
            if kv.count("=") != 1:
                raise Eingabefehler(f"--alt „{spec}“ braucht die Form Name:einmalig=5000,jaehrlich=1200.")
            key, val = (x.strip() for x in kv.split("="))
            kanon = "jaehrlich" if key == "jährlich" else key
            if kanon not in ("einmalig", "jaehrlich"):
                raise Eingabefehler(f"--alt „{spec}“: Unbekannter Schlüssel „{key}“ (erlaubt: einmalig, jaehrlich).")
            if kanon in vals:
                raise Eingabefehler(f"--alt „{spec}“: Schlüssel „{key}“ kommt doppelt vor.")
            vals[kanon] = val
        name = name.strip()
        e, j = num(vals.get("einmalig", "0")), num(vals.get("jaehrlich", "0"))
        nicht_negativ(**{f"„{name}“, einmalig": e, f"„{name}“, jährlich": j})
        e, j = gerundet(e), gerundet(j)
        zeilen.append(f"| {name} | {eur(e)} | {eur(j)} | {eur(e + j * a.jahre)} |")
    print("\n".join(zeilen))


def cmd_strom(a):
    nicht_negativ(Leistung=a.watt, Betriebsstunden=a.stunden, Strompreis=a.preis)
    kwh = genau(a.watt) / 1000 * genau(a.stunden)
    print(f"{gz(a.watt)} W × {gz(a.stunden)} h = {deutsch(kwh, 1)} kWh × {preis(a.preis)} €/kWh = {eur(kwh * genau(a.preis))} pro Jahr")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("amort")
    p.add_argument("--investition", type=arg_zahl, required=True)
    p.add_argument("--einsparung", type=arg_zahl, required=True)
    p.add_argument("--laufend", type=arg_zahl, default=0.0)
    p.add_argument("--periode", default="Monat")
    p.set_defaults(fn=cmd_amort)
    p = sub.add_parser("kosten")
    p.add_argument("--posten", nargs="+", required=True)
    p.set_defaults(fn=cmd_kosten)
    p = sub.add_parser("nwa")
    p.add_argument("datei")
    p.add_argument("--skala", default="1-10", help="zulässige Punkteskala, Standard 1-10")
    p.set_defaults(fn=cmd_nwa)
    p = sub.add_parser("tco")
    p.add_argument("--jahre", type=int, required=True)
    p.add_argument("--alt", action="append", required=True)
    p.set_defaults(fn=cmd_tco)
    p = sub.add_parser("strom")
    p.add_argument("--watt", type=arg_zahl, required=True)
    p.add_argument("--stunden", type=arg_zahl, default=8760)
    p.add_argument("--preis", type=arg_zahl, required=True)
    p.set_defaults(fn=cmd_strom)
    a = ap.parse_args()
    try:
        a.fn(a)
    except Eingabefehler as e:
        print(f"Fehler: {e}\nEs wurde nichts berechnet (Exit-Code 2).", file=sys.stderr)
        return 2
    print(regelstand_zeile(), file=sys.stderr)  # not in stdout: the tables there go into the documentation
    return 0


if __name__ == "__main__":
    sys.exit(main())
