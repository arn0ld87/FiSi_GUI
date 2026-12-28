#!/usr/bin/env bash
# Export einer Markdown-Arbeit nach PDF (Pandoc → Typst), DOCX oder HTML.
# Aufruf: export.sh <datei.md> <pdf|docx|html> [ausgabedatei] [NAME=wert …]
# Gestaltung des PDF: assets/fisi.typ (Regeln in references/gestaltung.md). Die Standardwerte
# stehen nur dort; dieses Skript reicht ausschließlich durch, was gesetzt ist.
# Optionen per Umgebungsvariable oder als NAME=wert hinter dem Format. Die zweite Form braucht ein KI-Lauf:
# Seine Freigabe gilt nur für Aufrufe, die mit „bash …/export.sh“ beginnen. TYPST, MMDC (Programme, die gestartet
# würden) und FORCE gehen nur als Umgebungsvariable.
#   TYPST=/pfad/zu/typst          Typst-Programm, falls nicht im PATH (PDF)
#   FONT=…  FONTSIZE=…pt  MARGIN=…mm                              (PDF)
#   ZEILENVORSCHUB=…pt            Zeilenabstand im Fließtext
#   TABELLENZEILE=…pt             Zeilenabstand in Tabellen
#   MAXIMGHEIGHT=0…1              größte Bildhöhe als Anteil der Satzspiegelhöhe (PDF)
#   FONTPATH=/ordner              weiterer Schriftordner neben assets/fonts
#   DECKBLATT=0|1                 Deckblatt aus dem Front-Matter; Standard: an, sobald das
#                                 Front-Matter „pruefnummer:“ enthält
#   TOC=0                         kein Inhaltsverzeichnis
#   LOF=1 LOT=1                   Abbildungs-/Tabellenverzeichnis im PDF
#   ANTRAG_PDF=antrag.pdf         genehmigter Projektantrag, wird nach dem Inhaltsverzeichnis
#   NACHWEIS_PDF=nachweis.pdf     eingebunden; ebenso das Nachweisblatt (braucht pdfinfo)
#   KURZTITEL="…" FUSSTEXT="…"    Kopfzeile links / Fußzeile links
#   MMDC=/pfad/zu/mmdc            mermaid-cli für ```mermaid-Blöcke
#   REFERENCE_DOCX=vorlage.docx   Word-Formatvorlage (Schule/Betrieb)
#   NUMBER_SECTIONS=1             Pandoc nummeriert die Überschriften (nur wenn das Markdown
#                                 selbst keine Nummern trägt; die Vorlagen tragen sie)
#   FORCE=1                       vorhandene Ausgabedatei ersetzen
# Bilder, die das Dokument einbindet, müssen vorhanden sein; sonst werden sie einzeln genannt (check_ressourcen.py).
# Exit 0 = Datei geschrieben, 2 = nichts geschrieben (Eingabe, Bild oder Werkzeug fehlt), 1 = Satzfehler.
set -euo pipefail

# Schalter gelten nur bei 1/true/yes/ja/on; FORCE=0 ist „aus“.
an() { [[ "${1:-}" =~ ^(1|true|yes|ja|on)$ ]]; }
aus() { [[ "${1:-}" =~ ^(0|false|no|nein|off)$ ]]; }
ende() { echo "$1" >&2; exit 2; }

# Programme kommen nur aus absoluten Ordnern des PATH außerhalb des Projektordners. Im Arbeitsordner liegen oft fremde
# Unterlagen; ein leerer oder relativer Eintrag fände dort auch ein Programm. Bis zum Ende der Schleife nur Bash selbst.
im_projekt() {
  local p="$1"
  [[ -n "${FISI_PROJEKT:-}" ]] || return 1
  p="$(cd -- "$p" 2>/dev/null && pwd -P)" || return 1
  while [[ -n "$p" ]]; do
    [[ "$p" -ef "$FISI_PROJEKT" ]] && return 0
    p="${p%/*}"
  done
  return 1
}
absolut() { [[ "$1" =~ ^(/|[A-Za-z]:[\\/]) ]]; }
sicher=""
IFS=: read -r -a ordner <<< "$PATH"
for o in ${ordner[@]+"${ordner[@]}"}; do
  if [[ "$o" == /* ]] && ! im_projekt "$o"; then sicher="${sicher:+$sicher:}$o"; fi
done
[[ -n "$sicher" ]] || ende "Der PATH enthält keinen brauchbaren Ordner – nichts geschrieben."
export PATH="$sicher"
unset PYTHONPATH BASH_ENV ENV   # nennen Code, der sonst mitliefe, auch relativ zum Arbeitsordner

# Absoluter Pfad eines Programms (Name oder Pfad aus einer Umgebungsvariable); leer, wenn es fehlt oder im Projekt liegt.
programm() {
  local p="$1"
  case "$p" in
    "") return 0 ;;
    */*|*\\*)
      if ! absolut "$p"; then
        [[ -z "${FISI_PROJEKT+x}" ]] || return 0      # von Hand darf es ./typst heißen
        p="$PWD/$p"
      fi
      ! im_projekt "${p%[/\\]*}" || return 0
      [[ -x "$p" && -f "$p" ]] && printf '%s' "$p"
      return 0 ;;
  esac
  type -P -- "$p" || true
}

in="${1:?Eingabedatei fehlt}"
hier="$(cd "$(dirname "$0")" && pwd -P)"
fmt="${2:?Format fehlt (pdf|docx|html)}"
out=""
shift 2
python="$(programm "${FISI_PYTHON:-python3}")"
[[ -n "$python" ]] || ende "python3 nicht gefunden – wird gebraucht, um Pfade und eingebundene Bilder zu prüfen. Nichts geschrieben."
for arg in "$@"; do
  if [[ "$arg" =~ ^([A-Z][A-Z_]*)=(.*)$ ]]; then
    name="${BASH_REMATCH[1]}" wert="${BASH_REMATCH[2]}"
    case "$name" in
      FONT|FONTSIZE|MARGIN|ZEILENVORSCHUB|TABELLENZEILE|MAXIMGHEIGHT|FONTPATH|DECKBLATT|TOC|LOF|LOT|ANTRAG_PDF|NACHWEIS_PDF|KURZTITEL|FUSSTEXT|REFERENCE_DOCX|NUMBER_SECTIONS)
        case "$name" in
          FONTPATH|ANTRAG_PDF|NACHWEIS_PDF|REFERENCE_DOCX) [[ -z "$wert" ]] || "$python" "$hier/_ziel.py" innerhalb "$wert" || exit 2 ;;
        esac
        export "$name=$wert" ;;
      FORCE) ende "FORCE geht nicht als Angabe hinter dem Format – nichts geschrieben. Ob eine vorhandene Datei ersetzt wird, entscheidet der Nutzer; sonst eine andere Zieldatei nennen." ;;
      TYPST|MMDC) ende "$name geht nur als Umgebungsvariable – nichts geschrieben." ;;
      *) ende "Unbekannte Option: $name – nichts geschrieben." ;;
    esac
  elif [[ -z "$out" ]]; then out="$arg"
  else ende "Mehr als eine Ausgabedatei angegeben: $out und $arg – nichts geschrieben."
  fi
done
out="${out:-${in%.*}.$fmt}"
skill="$(dirname "$hier")"
# Ein Name mit „-“ am Anfang wäre sonst eine Option für pandoc.
[[ "$in" == -* ]] && in="./$in"
[[ "$out" == -* ]] && out="./$out"

# Setzt die Oberfläche FISI_PROJEKT, bleiben Quelle, Ziel und die Dateien der Optionen in diesem Ordner.
"$python" "$hier/_ziel.py" innerhalb "$in" || exit 2
[[ -f "$in" ]] || ende "Eingabedatei nicht gefunden: $in"
[[ "$in" -ef "$out" ]] && ende "Ziel und Quelle sind dieselbe Datei ($in) – nichts geschrieben."
"$python" "$hier/_ziel.py" pruefe "$out" || exit 2
case "$fmt" in pdf|docx|html) ;; *) ende "Unbekanntes Format: $fmt (pdf|docx|html)" ;; esac
pandoc="$(programm pandoc)"
[[ -n "$pandoc" ]] || ende "pandoc nicht gefunden – bitte installieren (z. B. brew install pandoc)."
# Fehlende Bilder vorab melden: sonst bricht das PDF ohne Namen ab und DOCX/HTML entstehen mit Lücken.
"$python" "$hier/check_ressourcen.py" "$in" || exit 2

# Ab hier mit vollständigen Pfaden im Wurzelordner: Programme laden Einstellungen und Code aus dem Arbeitsordner und
# den Ordnern darüber (mermaid-cli z. B. .puppeteerrc.cjs), und der Arbeitsordner ist oft der Projektordner.
# Der temporäre Ordner taugt dafür nicht, in /tmp darf jeder Nutzer Dateien ablegen.
voll() { if absolut "$1"; then printf '%s' "$1"; else printf '%s' "$PWD/${1#./}"; fi; }
in_genannt="$in" out_genannt="$out"
typst="$(programm "${TYPST:-typst}")" mmdc="$(programm "${MMDC:-mmdc}")"   # ein relativer Pfad gilt ab dem Aufrufordner
in="$(voll "$in")" out="$(voll "$out")"
# Pandoc liest --resource-path als Liste. Ein Trennzeichen im Ordnernamen ergäbe mehrere Suchordner, auch fremde.
case "$OSTYPE" in msys*|cygwin*) trenner=";" ;; *) trenner=":" ;; esac
[[ "$(dirname "$in")" == *"$trenner"* ]] && ende "Der Ordnername enthält das Zeichen $trenner, damit findet Pandoc die Bilder nicht zuverlässig: $(dirname "$in") – nichts geschrieben. Ordner bitte umbenennen (auf dem Mac zeigt der Finder einen Doppelpunkt als Schrägstrich)."
for name in FONTPATH ANTRAG_PDF NACHWEIS_PDF REFERENCE_DOCX; do
  if [[ -n "${!name:-}" ]]; then export "$name=$(voll "${!name}")"; fi
done
# Nicht „mktemp -t“: Das übergeht auf dem Mac TMPDIR, und nur dort darf ein KI-Lauf in der Sandbox schreiben.
tmpbasis="${TMPDIR:-/tmp}"
tmp="$(mktemp -d "${tmpbasis%/}/fisi-export.XXXXXX")" || ende "Kein temporärer Ordner in $tmpbasis – nichts geschrieben."
tmp="$(voll "$tmp")"
trap 'rm -rf "$tmp"' EXIT
cd /

common=(--from=markdown+pipe_tables+grid_tables+yaml_metadata_block+implicit_figures
        --metadata=lang:de-DE --resource-path="$(dirname "$in")")
aus "${TOC:-}" || common+=(--toc --toc-depth=3)
# Die Vorlagen und check_doc.py arbeiten mit Nummern im Markdown („# 1 Einleitung“).
# Pandoc nummeriert deshalb nur auf ausdrücklichen Wunsch, sonst stünde „1 1 Einleitung“ im Ergebnis.
an "${NUMBER_SECTIONS:-}" && common+=(--number-sections)

# Mermaid-Diagramme vorab rendern und als Bild einbinden (PDF und HTML: SVG, DOCX: PNG).
if grep -q '^```mermaid' "$in"; then
  if [[ -n "$mmdc" ]]; then
    FISI_SH="$(programm sh)"
    export MERMAID_DIR="$tmp" MMDC="$mmdc" FISI_SH
    if [[ "$fmt" == docx ]]; then export MERMAID_FORMAT=png; else export MERMAID_FORMAT=svg; fi
    common+=(--lua-filter="$skill/assets/mermaid.lua")
  else
    echo "Hinweis: Mermaid-Blöcke gefunden, aber mmdc fehlt (npm install -g @mermaid-js/mermaid-cli oder MMDC=/pfad/zu/mmdc) – Diagramme bleiben als Code stehen. Alternativ vorher als Bild rendern und einbinden." >&2
  fi
fi

# Aus fremden Dateien kommen nur Bilder ins Ergebnis. Nach mermaid.lua, damit auch dessen Bilder dabei sind.
mkdir "$tmp/satz"
export MEDIA_DIR="$tmp/satz"
# In einem KI-Lauf müssen auch die Bilder im Projektordner liegen. Beim Export von Hand (FISI_BILDER_FREI=1)
# dürfen sie daneben liegen, etwa unter ../bilder.
if [[ -n "${FISI_PROJEKT+x}" ]] && ! an "${FISI_BILDER_FREI:-}"; then
  BILD_PRUEFER="$hier/_ziel.py" BILD_ORDNER="$(dirname "$in")" BILD_PYTHON="$python"
  export BILD_PRUEFER BILD_ORDNER BILD_PYTHON
else
  unset BILD_PRUEFER
fi
common+=(--lua-filter="$skill/assets/images.lua")

case "$fmt" in
  docx)
    args=("${common[@]}")
    [[ -n "${REFERENCE_DOCX:-}" ]] && args+=(--reference-doc="$REFERENCE_DOCX")
    "$pandoc" "$in" "${args[@]}" -o "$tmp/out.docx"
    "$python" "$hier/_ziel.py" ablegen "$tmp/out.docx" "$out" || exit 2
    echo "DOCX erstellt: $out_genannt (Inhaltsverzeichnis in Word mit F9 aktualisieren; Gestaltung nur mit REFERENCE_DOCX)"
    ;;
  pdf)
    [[ -n "$typst" ]] || ende "typst nicht gefunden – installieren (https://typst.app, z. B. brew install typst) oder TYPST=/pfad/zu/typst setzen. Nichts geschrieben."
    args=("${common[@]}" --to=typst --template="$skill/assets/pandoc-fisi.typ" --wrap=none --lua-filter="$skill/assets/table-widths.lua"
          --lua-filter="$skill/assets/table-captions.lua")
    # Nur Gesetztes geht an die Vorlage; alles andere bestimmt assets/fisi.typ.
    [[ -n "${FONT:-}" ]] && args+=(-V mainfont="$FONT")
    for paar in fontsize=FONTSIZE rand=MARGIN zeilenvorschub=ZEILENVORSCHUB tabellenzeile=TABELLENZEILE; do
      var="${paar#*=}"
      wert="${!var:-}"   # Inhalt der Umgebungsvariable, deren Name in var steht
      [[ -z "$wert" ]] && continue
      [[ "$wert" =~ ^[0-9]+(\.[0-9]+)?(pt|mm|cm)$ ]] || ende "Maßangabe nicht lesbar: $wert (erwartet z. B. 12pt, 30mm, 2.5cm)."
      args+=(-V "${paar%%=*}=$wert")
    done
    if [[ -n "${MAXIMGHEIGHT:-}" ]]; then
      [[ "$MAXIMGHEIGHT" =~ ^(0?\.[0-9]+|1(\.0+)?)$ ]] || ende "MAXIMGHEIGHT muss zwischen 0 und 1 liegen (z. B. 0.4)."
      args+=(-V bildhoehe="$(awk -v h="$MAXIMGHEIGHT" 'BEGIN { printf "%g%%", h * 100 }')")
    fi
    an "${LOF:-}" && args+=(-V lof=true)
    an "${LOT:-}" && args+=(-V lot=true)
    [[ -n "${KURZTITEL:-}" ]] && args+=(-M kurztitel="$KURZTITEL")
    [[ -n "${FUSSTEXT:-}" ]] && args+=(-M fusstext="$FUSSTEXT")
    # Deckblatt: ausdrücklich über DECKBLATT, sonst sobald das Front-Matter eine Prüflingsnummer führt.
    if an "${DECKBLATT:-}" || { ! aus "${DECKBLATT:-}" && grep -q '^pruefnummer:' "$in"; }; then
      args+=(-V deckblatt=true)
    elif [[ -z "${DECKBLATT:-}" ]]; then
      # Nur ein Hinweis, der Export läuft weiter: Ohne Front-Matter fehlen Deckblatt und Kopfzeilentext.
      vorlage="$skill/templates/ihk-projektdokumentation.md"
      if [[ "$(head -n 1 "$in")" != "---" ]]; then
        echo "Hinweis: Die Datei hat kein Front-Matter (Kopfangaben zwischen zwei ---Zeilen am Dateianfang). Das PDF hat dann kein Deckblatt und eine leere Kopfzeile. Den Kopf aus der Vorlage übernehmen: $vorlage" >&2
      else
        echo "Hinweis: Im Front-Matter fehlt die Zeile pruefnummer:. Ohne sie gibt es kein Deckblatt (oder DECKBLATT=1 setzen). Muster in der Vorlage: $vorlage" >&2
      fi
    fi

    # Antrag und Nachweisblatt als PDF-Seiten einbinden.
    # Als Variable (-V), nicht als Metadatum: Metadaten maskiert Pandoc für Typst (_ wird \_).
    einbinden=""
    nr=0
    for datei in "${ANTRAG_PDF:-}" "${NACHWEIS_PDF:-}"; do
      [[ -z "$datei" ]] && continue
      [[ -f "$datei" ]] || ende "Einzubindende PDF nicht gefunden: $datei"
      pdfinfo="$(programm pdfinfo)"
      [[ -n "$pdfinfo" ]] || ende "pdfinfo (poppler) fehlt – wird gebraucht, um die Seitenzahl von $datei zu lesen. Nichts geschrieben."
      seiten="$("$pdfinfo" "$datei" 2>/dev/null | awk '/^Pages:/ { print $2 }')"
      [[ "$seiten" =~ ^[0-9]+$ ]] || ende "Seitenzahl von $datei nicht lesbar (keine gültige PDF?). Nichts geschrieben."
      nr=$((nr + 1))
      cp "$datei" "$tmp/satz/einbinden-$nr.pdf"
      einbinden+="(\"einbinden-$nr.pdf\", $seiten), "
    done
    [[ -n "$einbinden" ]] && args+=(-V einbinden="$einbinden")

    # Typst darf nur diesen Ordner lesen: Rohblöcke ({=typst}) und Front-Matter-Werte sind Code und
    # könnten sonst mit read() jede Datei des Nutzers ins PDF holen.
    typ="$tmp/satz/arbeit.typ"
    "$pandoc" "$in" "${args[@]}" -o "$typ" || { [[ $? -eq 2 ]] && exit 2; echo "Pandoc konnte die Typst-Quelle nicht erzeugen." >&2; exit 1; }
    fonts=(--font-path "$skill/assets/fonts")
    [[ -n "${FONTPATH:-}" ]] && fonts+=(--font-path "$FONTPATH")
    if ! "$typst" compile --root "$tmp/satz" "${fonts[@]}" "$typ" "$tmp/out.pdf" 2> "$tmp/typst.log"; then
      echo "Typst-Lauf fehlgeschlagen:" >&2
      head -40 "$tmp/typst.log" >&2
      exit 1
    fi
    grep -i 'warning' -A4 "$tmp/typst.log" | head -20 >&2 || true
    "$python" "$hier/_ziel.py" ablegen "$tmp/out.pdf" "$out" || exit 2
    echo "PDF erstellt: $out_genannt (prüfen mit: python3 scripts/check_pdf.py \"$out_genannt\" --quelle \"$in_genannt\")"
    ;;
  html)
    # Ohne --embed-resources: das würde auch einbetten, worauf <iframe>, <script> oder „css:“ zeigen.
    "$pandoc" "$in" "${common[@]}" --standalone --metadata=title-prefix:"" -o "$tmp/out.html"
    "$python" "$hier/_ziel.py" ablegen "$tmp/out.html" "$out" || exit 2
    echo "HTML erstellt: $out_genannt"
    ;;
esac
