"""Befund und Bericht für die Prüfskripte (nur Standardbibliothek).

Die Skripte liefern Befunde; dieses Modul hält den gemeinsamen Vertrag:

EXIT-CODE-VERTRAG
  0  Kein Befund, der zählt. Das heißt nie „bestanden“ oder „abgabefertig“.
  1  Mindestens ein Befund mit Gewicht „immer“, oder mit --strict einer mit Gewicht „strict“.
  2  Nichts geprüft (Datei fehlt, Format oder Konverter fehlt, Eingabe nicht belastbar).

JSON (--json): datei, exit_code, exit_grund, profil, quelle, regelstand (datum, sha256), die Kennzahlen des Skripts und
befunde. Jeder Befund hat regel, kategorie, stufe, gewicht, zeile, stelle, befund, hinweise;
dazu stufe_katalog (nur nach einer Abwertung) und daten (nur wenn die Regel Werte mitgibt).
hinweise enthält Kennungen; hinweistexte (nur wenn welche vorkommen) nennt ihren Wortlaut.
Bei Exit 2 besteht die Ausgabe aus exit_code und fehler.
"""
from __future__ import annotations

import hashlib
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Befund:
    regel: str  # stabile Kennung „kategorie.name“; Tests und Abnehmer hängen daran, nicht am Wortlaut
    befund: str
    zeile: int | None = None
    stelle: str = ""
    stufe: str = ""  # V, P-A, P-H, E; leer, wenn es für die Einstufung keinen Beleg gibt
    gewicht: str = "hinweis"
    hinweise: list[str] = field(default_factory=list)
    stufe_katalog: str | None = None
    herkunft: str = ""
    daten: dict = field(default_factory=dict)

    @property
    def kategorie(self) -> str:
        return self.regel.split(".")[0]

    def als_dict(self) -> dict:
        d = {"regel": self.regel, "kategorie": self.kategorie, "stufe": self.stufe, "gewicht": self.gewicht,
             "zeile": self.zeile, "stelle": self.stelle, "befund": self.befund, "hinweise": self.hinweise}
        for feld in ("stufe_katalog", "herkunft", "daten"):
            if getattr(self, feld):
                d[feld] = getattr(self, feld)
        return d


def regelstand() -> dict:
    """The rules that made this result: research date from profile.json and a digest of the files that hold them.

    A version number does not tell two states between releases apart. Hashed are the running script, the shared
    modules and the profile, so the browser gets the same digest as python3. Line ends of a Windows checkout do not count.
    """
    ordner = Path(__file__).resolve().parent
    profil = ordner.parent / "profiles" / "profile.json"
    namen = sorted({"_bericht.py", "_markdown.py", "check_doc.py", Path(sys.argv[0]).name})
    digest = hashlib.sha256()
    for pfad in [*(ordner / n for n in namen if (ordner / n).is_file()), profil]:
        digest.update(pfad.name.encode() + b"\0" + pfad.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return {"datum": json.loads(profil.read_text(encoding="utf-8")).get("stand", ""), "sha256": digest.hexdigest()}


def regelstand_zeile() -> str:
    stand = regelstand()
    return f"Regelstand: {stand['datum']}, sha256 {stand['sha256'][:16]}"


def exit_stand(befunde: list[Befund], strict: bool) -> tuple[int, str]:
    """Exit-Code und der Grund dafür als Schlüssel: „immer“, „strict“ oder „ok“."""
    if any(b.gewicht == "immer" for b in befunde):
        return 1, "immer"
    if strict and any(b.gewicht == "strict" for b in befunde):
        return 1, "strict"
    return 0, "ok"


def nichts_geprueft(grund: str, als_json: bool, quelle: dict | None = None) -> int:
    if als_json:
        print(json.dumps({"exit_code": 2, "fehler": grund, **({"quelle": quelle} if quelle else {})},
                         ensure_ascii=False))
    else:
        print(f"Fehler: {grund}\nEs wurde nichts geprüft (Exit-Code 2).", file=sys.stderr)
    return 2


def _zeile(b: Befund, hinweistexte: dict[str, str]) -> str:
    ort = f"Z. {b.zeile}" if b.zeile else b.stelle
    zusatz = "".join(" " + hinweistexte.get(h, h) for h in b.hinweise)
    return (f"[{b.stufe}] " if b.stufe else "") + (f"{ort}: " if ort else "") + b.befund + zusatz


def melde(befunde: list[Befund], *, datei: str, als_json: bool, strict: bool, gruende: dict[str, str],
          schluss: str, quelle: dict | None = None, profil: str | None = None, kennzahlen: dict | None = None,
          kopf: list[str] | None = None, gruppen: dict[str, str] | None = None,
          hinweistexte: dict[str, str] | None = None) -> int:
    """Gibt den Bericht aus und liefert den Exit-Code.

    kopf: Zeilen des Skripts vor der Befundliste (Kennzahlen im Klartext).
    gruppen: Kategorie -> Überschrift; ohne Angabe eine Liste in der Reihenfolge der Befunde.
    gruende: Wortlaut zu den Schlüsseln aus exit_stand().
    """
    code, stand = exit_stand(befunde, strict)
    texte = hinweistexte or {}
    if als_json:
        genutzt = {h: texte[h] for b in befunde for h in b.hinweise if h in texte}
        print(json.dumps({"datei": datei, "exit_code": code, "exit_grund": gruende[stand], "profil": profil,
                          "quelle": quelle, "regelstand": regelstand(), **(kennzahlen or {}),
                          **({"hinweistexte": genutzt} if genutzt else {}), "befunde": [b.als_dict() for b in befunde]},
                         ensure_ascii=False, indent=2))
        return code
    for z in kopf or []:
        print(z)
    if gruppen:
        rest = sorted({b.kategorie for b in befunde} - set(gruppen))
        for kat, titel in [*gruppen.items(), *((k, k) for k in rest)]:
            teil = [b for b in befunde if b.kategorie == kat]
            print(f"\n## {titel} ({len(teil)})")
            for b in teil:
                print("- " + _zeile(b, texte))
    else:
        print(f"\n## Befunde ({len(befunde)})")
        for b in befunde:
            print("- " + _zeile(b, texte))
    print(f"\nExit-Code {code}: {gruende[stand]}.")
    print(schluss)
    print(regelstand_zeile())
    return code
