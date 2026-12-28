#!/usr/bin/env python3
"""Pfade für export.sh prüfen und die fertige Datei ablegen (nur Standardbibliothek).

Aufruf: _ziel.py innerhalb <pfad> …      jeder Pfad liegt im Projektordner (FISI_PROJEKT; ohne die Variable gilt keine Grenze)
        _ziel.py bild <ordner> <src>     dasselbe für ein Bild, wie Pandoc es ab <ordner> sucht
        _ziel.py pruefe <ziel>           dorthin darf geschrieben werden
        _ziel.py ablegen <datei> <ziel>  <datei> nach <ziel> bringen: noch einmal prüfen, daneben schreiben, umbenennen
Exit 0 = in Ordnung, 2 = abgelehnt oder nicht geschrieben (Grund auf stderr).

Eine Verknüpfung ist nie ein Ziel, auch keine, die ins Leere zeigt: Beim Schreiben würde ihr gefolgt.
"""
from __future__ import annotations

import os
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _markdown import LoadError, pruefe_grenze  # noqa: E402
from check_ressourcen import entschluesseln  # noqa: E402

SCHALTER_AN = {"1", "true", "yes", "ja", "on"}  # wie an() in export.sh


def pruefe_bild(ordner: Path, src: str) -> None:
    """Pandoc nimmt den Pfad wörtlich oder mit aufgelösten %-Zeichen; beide Lesarten müssen im Projekt liegen."""
    if src.lower().startswith("file:"):
        raise LoadError(f"Bilder nur mit Pfad einbinden, nicht als file:-Adresse: {src}")
    for name in {src, entschluesseln(src)}:
        pruefe_grenze(ordner / name)


def pruefe_ziel(ziel: Path) -> None:
    if ziel.is_symlink():
        raise LoadError(f"{ziel} ist eine Verknüpfung – dorthin wird nicht geschrieben. Verknüpfung entfernen oder eine andere Zieldatei nennen.")
    pruefe_grenze(ziel)
    if ziel.exists():
        if not ziel.is_file():
            raise LoadError(f"{ziel} ist keine Datei – nichts geschrieben.")
        if os.environ.get("FORCE", "") not in SCHALTER_AN:
            raise LoadError(f"{ziel} existiert bereits – nichts geschrieben. Mit FORCE=1 ersetzen oder dritte Angabe als Zieldatei nutzen.")
        if not os.access(ziel, os.W_OK):  # os.replace würde eine schreibgeschützte Datei einfach austauschen
            raise LoadError(f"{ziel} ist schreibgeschützt – nichts geschrieben.")


def ablegen(datei: Path, ziel: Path) -> None:
    pruefe_ziel(ziel)
    if ziel.exists():
        modus = ziel.stat().st_mode & 0o777
    else:
        maske = os.umask(0o077)
        os.umask(maske)
        modus = 0o666 & ~maske
    fd, neben = tempfile.mkstemp(dir=ziel.parent, prefix=f".{ziel.stem}-")
    try:
        with os.fdopen(fd, "wb") as aus, datei.open("rb") as ein:
            shutil.copyfileobj(ein, aus)
        os.chmod(neben, modus)
        pruefe_ziel(ziel)            # das Kopieren hat Zeit gekostet
        os.replace(neben, ziel)      # ersetzt den Eintrag im Ordner und folgt keiner Verknüpfung
    except BaseException:
        Path(neben).unlink(missing_ok=True)
        raise


def main(argv: list[str]) -> int:
    try:
        if len(argv) >= 3 and argv[1] == "innerhalb":
            for pfad in argv[2:]:
                pruefe_grenze(Path(pfad))
        elif len(argv) == 4 and argv[1] == "bild":
            pruefe_bild(Path(argv[2]), argv[3])
        elif len(argv) == 3 and argv[1] == "pruefe":
            pruefe_ziel(Path(argv[2]))
        elif len(argv) == 4 and argv[1] == "ablegen":
            ablegen(Path(argv[2]), Path(argv[3]))
        else:
            print(__doc__, file=sys.stderr)
            return 2
    except LoadError as e:
        print(e, file=sys.stderr)
        return 2
    except OSError as e:
        print(f"Nicht geschrieben: {e.strerror or e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
