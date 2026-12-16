// Erzeugt von scripts/export.sh über Pandoc (-t typst). Gestaltung: assets/fisi.typ.
#let horizontalrule = line(length: 100%, stroke: 0.4pt + luma(140))

#show terms.item: it => block(breakable: false)[
  #text(weight: "bold")[#it.term]
  #block(inset: (left: 1.5em, top: -0.4em))[#it.description]
]

$if(highlighting-definitions)$
$highlighting-definitions$

$endif$
${ fisi() }

#set smartquote(enabled: false)

#show: doc => fisi(
$if(title)$
  titel: [$title$],
$endif$
$if(subtitle)$
  untertitel: [$subtitle$],
$endif$
$if(author)$
  name: [$for(author)$$author$$sep$, $endfor$],
$endif$
$if(kurztitel)$
  kurztitel: [$kurztitel$],
$endif$
$if(fusstext)$
  fusstext: [$fusstext$],
$endif$
$if(date)$
  datum: [$date$],
$endif$
$if(deckblatt)$
  deckblatt: (
    ([Projektthema], [$title$]),
    ([Name, Vorname], [$for(author)$$author$$sep$, $endfor$]),
    ([Prüflingsnummer], [$pruefnummer$]),
    ([Ausbildungsberuf], [$beruf$]),
    ([Ausbildungsbetrieb], [$ausbildungsbetrieb$]),
$if(praktikumsbetrieb)$
    ([Praktikumsbetrieb], [$praktikumsbetrieb$]),
$endif$
    ([Projektzeitraum], [$projektzeitraum$]),
  ),
$endif$
  inhaltsverzeichnis: $if(toc)$true$else$false$endif$,
  verzeichnistiefe: $if(toc-depth)$$toc-depth$$else$3$endif$,
  abbildungsverzeichnis: $if(lof)$true$else$false$endif$,
  tabellenverzeichnis: $if(lot)$true$else$false$endif$,
  einbinden: ($if(einbinden)$$einbinden$$endif$),
$if(mainfont)$
  schrift: "$mainfont$",
$endif$
$if(fontsize)$
  schriftgrad: $fontsize$,
$endif$
$if(zeilenvorschub)$
  zeilenvorschub: $zeilenvorschub$,
$endif$
$if(tabellenzeile)$
  tabellenzeile: $tabellenzeile$,
$endif$
$if(rand)$
  rand: $rand$,
$endif$
$if(bildhoehe)$
  bildhoehe: $bildhoehe$,
$endif$
  doc,
)

$for(include-before)$
$include-before$

$endfor$
$body$
$for(include-after)$

$include-after$
$endfor$
