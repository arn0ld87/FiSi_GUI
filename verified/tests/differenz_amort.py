#!/usr/bin/env python3
"""Differential test: payback period of wirtschaftlichkeit.py against the proved Rattle version.

Usage (from verified/):
  python3 tests/differenz_amort.py --rattle bazel-bin/amort_cli/amort_cli [--faelle 50000] [--seed 1]

Python receives the amounts in German notation through the same path as the command line
(num() in wirtschaftlichkeit.py), Rattle receives them as whole cents. Compared is the line
"→ ab <Periode> N positiv" or "Keine monetäre Amortisation".

Exit code: 0 no difference, 1 differences found, 2 usage error.
"""
from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import random
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

# Cases that floating point tends to break: the quotient is a whole number, but not exactly as a float.
FESTE_FAELLE = [
    (43910, 18890, 14499),  # 439,10 / (188,90 - 144,99) = 10; float gave 11
    (110, 10, 0),           # 1,10 / 0,10 = 11
    (30, 10, 0),            # 0,30 / 0,10 = 3
    (420000, 35000, 0),     # 4.200 / 350 = 12
    (371000, 38500, 1402),  # example from the skill's README
    (100, 100, 100),        # net saving 0
    (100, 50, 80),          # net saving negative
    (0, 100, 0),            # no investment
    (1, 1, 0),
    (999999999, 1, 0),
]


def lade_wirtschaftlichkeit(fisi: Path):
    pfad = fisi / "facharbeit/abschlussarbeit/scripts/wirtschaftlichkeit.py"
    if not pfad.is_file():
        sys.exit(f"Nicht gefunden: {pfad}")
    sys.path.insert(0, str(pfad.parent))
    spec = importlib.util.spec_from_file_location("wirtschaftlichkeit", pfad)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def deutsch(cent: int) -> str:
    """Cents as an amount in German notation: 123456 -> "1.234,56"."""
    euro, rest = divmod(cent, 100)
    return f"{euro:,}".replace(",", ".") + f",{rest:02d}"


def python_ergebnis(w, inv: int, ein: int, lauf: int) -> str:
    a = argparse.Namespace(
        investition=w.num(deutsch(inv)),
        einsparung=w.num(deutsch(ein)),
        laufend=w.num(deutsch(lauf)),
        periode="Monat",
    )
    puffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(puffer):
            w.cmd_amort(a)
    except w.Eingabefehler as e:
        return f"eingabefehler: {e}"
    text = puffer.getvalue()
    if "Keine monetäre Amortisation" in text:
        return "keine"
    m = re.search(r"→ ab Monat (\d+) positiv", text)
    return m.group(1) if m else f"unlesbar: {text[:80]!r}"


def faelle(anzahl: int, rng: random.Random):
    yield from FESTE_FAELLE
    for _ in range(anzahl):
        if rng.random() < 0.4:
            # The investment is a multiple of the net saving: this is where rounding shows.
            netto = rng.randint(1, 500_00)
            lauf = rng.randint(0, 200_00)
            yield (netto * rng.randint(0, 400), netto + lauf, lauf)
        else:
            yield (rng.randint(0, 5_000_000_00), rng.randint(0, 100_000_00), rng.randint(0, 50_000_00))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--fisi", type=Path, default=REPO, help="root of FiSi_GUI (default: this repository)")
    p.add_argument("--rattle", type=Path, required=True, help="the built amort_cli")
    p.add_argument("--faelle", type=int, default=20000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--zeige", type=int, default=15, help="print at most this many differences")
    a = p.parse_args()

    w = lade_wirtschaftlichkeit(a.fisi)
    liste = list(faelle(a.faelle, random.Random(a.seed)))
    eingabe = "".join(f"{i} {e} {l}\n" for i, e, l in liste)
    lauf = subprocess.run([str(a.rattle)], input=eingabe, capture_output=True, text=True, check=True)
    rattle = lauf.stdout.split()
    if len(rattle) != len(liste):
        print(f"Rattle lieferte {len(rattle)} Zeilen für {len(liste)} Fälle", file=sys.stderr)
        return 2

    abweichungen = []
    for (inv, ein, lauf_), r in zip(liste, rattle):
        py = python_ergebnis(w, inv, ein, lauf_)
        if py != r:
            abweichungen.append((inv, ein, lauf_, py, r))

    print(f"Amortisation: {len(liste)} Fälle (Seed {a.seed}), {len(abweichungen)} Abweichungen")
    for inv, ein, lauf_, py, r in abweichungen[: a.zeige]:
        print(f"  Investition {deutsch(inv)} €, Einsparung {deutsch(ein)} €, laufend {deutsch(lauf_)} €: "
              f"Python {py}, Rattle (bewiesen) {r}")
    return 1 if abweichungen else 0


if __name__ == "__main__":
    sys.exit(main())
