// fisi.typ – Gestaltung für Projektdokumentation und Projektantrag (Typst ≥ 0.14).
// Vorbild ist der eingereichte Antrag: eine Schriftfamilie, Schwarz, graue Haarlinien,
// Tabellen nur mit waagerechten Linien, Kopfzeile mit Kurztitel und Name,
// Fußzeile mit „Seite x von y“. Maße und ihre Herkunft: references/gestaltung.md.
// Diese Datei wird von pandoc-fisi.typ als Partial eingebunden; sie darf deshalb
// kein Dollarzeichen enthalten.

#let fisi-linie = luma(140)          // LaTeX gray 0.55
#let fisi-strich = 0.4pt + fisi-linie

// Inhalt oder Zeichenkette als reinen Text lesen (für Vergleiche mit Überschriften).
#let fisi-text(x) = {
  if x == none { "" }
  else if type(x) == str { x }
  else if x.has("text") { x.text }
  else if x.has("children") { x.children.map(fisi-text).join("") }
  else if x.has("body") { fisi-text(x.body) }
  else if x.func() == [ ].func() { " " }
  else { "" }
}

// Seite x von y. Der Hauptteil zählt ab dem Deckblatt; jeder Teil mit eigener
// Seitenzählung (Kunden-, Administratordokumentation) zählt ab 1 und kennt seine eigene Summe.
#let fisi-seite() = context {
  let hier = here().page()
  let starts = query(<fisi-teilbeginn>).map(m => m.location().page())
  let ende = counter(page).final().first()
  let vor = starts.filter(p => p <= hier)
  let nach = starts.filter(p => p > hier)
  let letzte = if nach.len() > 0 { nach.first() - 1 } else { none }
  let summe = if vor.len() == 0 {
    if letzte == none { ende } else { letzte }
  } else if letzte == none {
    ende
  } else {
    letzte - vor.last() + 1
  }
  [Seite #counter(page).get().first() von #summe]
}

// Title of the part the current page belongs to, none in the main text. The header is
// evaluated before the page body, so a state set by the heading would arrive one page late.
#let fisi-teil() = {
  let hier = here().page()
  let vor = query(<fisi-teilbeginn>).filter(m => m.location().page() <= hier)
  if vor.len() > 0 { vor.last().value } else { none }
}

// Eine PDF-Datei seitenweise in den Satzspiegel einbinden (Antrag, Nachweisblatt).
// Kopf- und Fußzeile bleiben stehen, damit die Seitenzählung durchläuft.
#let fisi-pdf(pfad, seiten) = {
  for n in range(1, seiten + 1) {
    pagebreak(weak: true)
    align(center + horizon, box(stroke: fisi-strich,
      image(pfad, page: n, width: 100%, height: 100%, fit: "contain")))
  }
  pagebreak(weak: true)
}

// Caption line above a table (set by table-captions.lua): stays on the page where the table
// starts. No spacing here: an explicit value would widen the gap to the table.
#let fisi-tabellentitel(body) = block(sticky: true, body)

#let fisi(
  titel: none,
  untertitel: none,
  name: none,
  kurztitel: none,           // Kopfzeile links; Standard: Untertitel oder Titel
  fusstext: none,            // Fußzeile links, z. B. Prüflingsnummer
  deckblatt: (),             // Paare (Bezeichnung, Wert); leer = kein Deckblatt
  datum: none,
  inhaltsverzeichnis: true,
  verzeichnistiefe: 3,
  abbildungsverzeichnis: false,
  tabellenverzeichnis: false,
  einbinden: (),             // Paare (Pfad, Seitenzahl): PDF-Seiten nach dem Inhaltsverzeichnis
  eigene-zaehlung: ("Kundendokumentation", "Administratordokumentation"),
  schrift: "Carlito",
  schriftgrad: 11pt,
  zeilenvorschub: 20.14pt,   // 1,5-zeilig nach Word-Maß für Carlito/Calibri 11 pt
  tabellenzeile: 13.43pt,    // einzeilig
  rand: 25mm,
  bildhoehe: 45%,            // größte Bildhöhe als Anteil der Satzspiegelhöhe
  sprache: "de",
  body,
) = {
  let kopf-links = if kurztitel != none { kurztitel } else if untertitel != none { untertitel } else { titel }

  set document(title: fisi-text(titel), author: fisi-text(name))
  set text(font: schrift, size: schriftgrad, lang: sprache, fill: black,
    top-edge: 0.8em, bottom-edge: -0.2em, hyphenate: true, number-type: "lining")
  set par(justify: true, leading: zeilenvorschub - schriftgrad,
    spacing: 1.5 * zeilenvorschub - schriftgrad)
  // Wortabstände im Blocksatz dehnen, aber kaum stauchen: gestauchte Abstände liest
  // die Textentnahme als fehlende Leerzeichen.
  set par(justification-limits: (spacing: (min: 90%, max: 160%)))
  set page(
    paper: "a4",
    margin: (x: rand, top: rand, bottom: rand),
    header-ascent: 7mm,
    footer-descent: 7mm,
    header: context {
      set text(size: 9pt)
      set par(leading: 2pt, justify: false)
      let teil = fisi-teil()
      grid(columns: (1fr, auto), column-gutter: 1em,
        if teil != none { teil } else { kopf-links }, name)
      v(-6pt)
      line(length: 100%, stroke: fisi-strich)
    },
    footer: {
      set text(size: 9pt)
      set par(leading: 2pt, justify: false)
      line(length: 100%, stroke: fisi-strich)
      v(-6pt)
      grid(columns: (1fr, auto), column-gutter: 1em, fusstext, fisi-seite())
    },
  )

  // Überschriften: schwarz, fett, höchstens 13 pt; die Nummer steht im Markdown.
  set heading(numbering: none)
  show heading: set text(weight: "bold", hyphenate: false)
  show heading: set par(justify: false, leading: 4pt)
  show heading.where(level: 1): set text(size: 13pt)
  show heading.where(level: 1): set block(above: 26pt, below: 14pt, sticky: true)
  show heading.where(level: 2): set text(size: 11pt)
  show heading.where(level: 2): set block(above: 22pt, below: 12pt, sticky: true)
  show heading.where(level: 3): set text(size: 11pt)
  show heading.where(level: 3): set block(above: 22pt, below: 12pt, sticky: true)
  show heading.where(level: 4): set text(size: 11pt, weight: "regular", style: "italic")
  show heading.where(level: 4): set block(above: 20pt, below: 12pt, sticky: true)

  // Teile mit eigener Seitenzählung beginnen auf neuer Seite bei 1.
  show heading.where(level: 1): it => {
    if fisi-text(it.body).trim() in eigene-zaehlung {
      pagebreak(weak: true)
      counter(page).update(1)
      [#metadata(it.body) <fisi-teilbeginn>]
    }
    it
  }

  // Listen eng, wie im Antrag.
  set list(indent: 0pt, body-indent: 0.9em, marker: [•])
  set enum(indent: 0pt, body-indent: 0.9em)

  // Tabellen: nur waagerechte Linien, einzeilig, linksbündig, Kopfzeile fett.
  set table(
    inset: (x: 5pt, y: 5pt),
    stroke: (x, y) => (top: fisi-strich, bottom: fisi-strich),
    align: left + top,
  )
  show table: set par(justify: false, leading: tabellenzeile - schriftgrad)
  // Tabellen ohne Breitenangabe füllen den Satzspiegel (die letzte Spalte nimmt den Rest);
  // Spalten ohne Ausrichtung im Markdown stehen linksbündig.
  show table: it => {
    let sp = it.columns
    let aus = it.align
    let breit = type(sp) == array and sp.len() > 0 and sp.all(c => c == auto)
    let mittig = type(aus) == array and aus.contains(auto)
    if breit or mittig {
      let felder = it.fields()
      let kinder = felder.remove("children")
      if breit { felder.insert("columns", (auto,) * (sp.len() - 1) + (1fr,)) }
      if mittig { felder.insert("align", aus.map(a => if a == auto { left + top } else { a + top })) }
      table(..felder, ..kinder)
    } else { it }
  }
  show figure.where(kind: table): set align(left)
  show table: set text(hyphenate: true)
  show table.cell.where(y: 0): set text(weight: "bold")
  show figure.where(kind: table): set block(breakable: true)
  show figure: set block(above: 14pt, below: 14pt)

  // Beschriftungen stehen ausgeschrieben im Markdown („Abb. 3: …“), keine zweite Zählung.
  set figure(numbering: none)
  show figure.caption: it => block(width: 100%, {
    set text(size: 10pt)
    set par(justify: false, leading: 3pt)
    it.body
  })

  // Bilder nie breiter als der Satzspiegel und nie höher als der eingestellte Anteil.
  show image: it => layout(platz => {
    let grenze = (297mm - 2 * rand) * bildhoehe
    let m = measure(it, width: platz.width)
    if m.height > grenze + 0.5pt { image(it.source, height: grenze, fit: "contain") } else { it }
  })

  // Code: Blöcke kleiner, mit Linie links; keine Farbe.
  show raw: set text(size: 9pt, top-edge: 0.8em, bottom-edge: -0.2em)
  show raw.where(block: true): it => block(width: 100%, inset: (left: 8pt, y: 4pt),
    stroke: (left: fisi-strich), {
      set par(justify: false, leading: 3pt)
      it
    })
  show link: set text(fill: black)
  // Verzeichnisse: enger als der Fließtext; Teile mit eigener Zählung beginnen bei Seite 1.
  show outline: set par(leading: 4pt, justify: false)
  show outline.entry: set block(above: 5pt, below: 5pt)
  show outline.entry.where(level: 1): set text(weight: "bold")
  show outline.entry.where(level: 1): set block(above: 10pt)
  show outline.entry: it => {
    if it.element.func() == heading and it.level == 1 and fisi-text(it.element.body).trim() in eigene-zaehlung {
      link(it.element.location(), it.indented(it.prefix(), [#it.body() #box(width: 1fr, it.fill) 1]))
    } else { it }
  }

  // ---- Deckblatt (Seite 1)
  if deckblatt.len() > 0 {
    page(header: none, footer: none, {
      set par(justify: false)
      v(22mm)
      if untertitel != none { text(size: 11pt, untertitel); parbreak() }
      v(4mm)
      text(size: 18pt, weight: "bold", hyphenate: false, titel)
      v(1fr)
      table(
        columns: (auto, 1fr),
        column-gutter: 4mm,
        ..deckblatt.map(p => (text(weight: "regular", p.at(0)), text(weight: "bold", p.at(1)))).flatten()
      )
      if datum != none { v(8mm); text(size: 10pt)[Abgabe: #datum] }
      v(18mm)
    })
  } else if titel != none {
    // Ohne Deckblatt (Antrag, Schularbeit): Titelblock im Textfluss.
    block(below: 14pt, {
      set par(justify: false)
      if untertitel != none { untertitel; linebreak() }
      text(size: 14pt, weight: "bold", hyphenate: false, titel)
      if name != none { linebreak(); name }
      if datum != none { [ · ]; datum }
    })
  }

  // ---- Verzeichnisse auf gesondertem Blatt
  if inhaltsverzeichnis {
    outline(title: [Inhaltsverzeichnis], depth: verzeichnistiefe)
    if abbildungsverzeichnis {
      v(10pt)
      outline(title: [Abbildungsverzeichnis], target: figure.where(kind: image))
    }
    if tabellenverzeichnis {
      v(10pt)
      outline(title: [Tabellenverzeichnis], target: figure.where(kind: table))
    }
    pagebreak(weak: true)
  }

  // ---- Eingebundene PDF-Seiten (Projektantrag, Nachweisblatt)
  for (pfad, seiten) in einbinden { fisi-pdf(pfad, seiten) }

  body
}
