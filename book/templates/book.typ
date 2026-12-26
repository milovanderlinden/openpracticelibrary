#let horizontalrule = line(start: (25%,0%), end: (75%,0%))

#show terms.item: it => block(breakable: false)[
  #text(weight: "bold")[#it.term]
  #block(inset: (left: 1.5em, top: -0.4em))[#it.description]
]

#set table(
  inset: 6pt,
  stroke: none
)

#show figure.where(
  kind: table
): set figure.caption(position: $if(table-caption-position)$$table-caption-position$$else$top$endif$)

#show figure.where(
  kind: image
): set figure.caption(position: $if(figure-caption-position)$$figure-caption-position$$else$bottom$endif$)

$if(highlighting-definitions)$
$highlighting-definitions$
$endif$

#let content-to-string(content) = {
  if content.has("text") {
    content.text
  } else if content.has("children") {
    content.children.map(content-to-string).join("")
  } else if content.has("body") {
    content-to-string(content.body)
  } else if content == [ ] {
    " "
  }
}

// The site's house colours (tailwind.config.js): brand blue, link blue, and one colour per part of the Mobius Loop.
#let house-blue = rgb("#154273")
#let link-blue = rgb("#007bc7")
#let part-colors = (
  Foundation: rgb("#a54ccf"),
  Discover: rgb("#00a6e7"),
  Decide: rgb("#ec6624"),
  Deliver: rgb("#76b82a"),
)
#let part-number = counter("part")
#let is-part(h) = { let s = content-to-string(h.body); s != none and s.starts-with("Part: ") }
// A section of the book starts with a level 1 heading labelled "section-…" (scripts/export-book.py):
// a part of the loop ("Part: Foundation"), the introduction, contributing, the blog or the references.
#let is-section(h) = h.has("label") and str(h.label).starts-with("section-")
#let section-name(h) = content-to-string(h.body).replace(regex("^Part: "), "")
#let section-fill(h) = part-colors.at(section-name(h), default: house-blue)

// The section a page belongs to: the last section that starts on or before it.
#let section-at(page-here) = {
  let before = query(heading.where(level: 1)).filter(h => is-section(h) and h.location().page() <= page-here)
  if before.len() > 0 {
    (name: section-name(before.last()), fill: section-fill(before.last()))
  } else {
    (name: "Open Practice Library", fill: house-blue)
  }
}
#let starts-section(page-here) = query(heading.where(level: 1)).any(h => is-section(h) and h.location().page() == page-here)

// A line of a contents page: the title, dots, and the page number, all a link to the chapter.
#let contents-entry(h, title: none, size: 10pt, fill: black, weight: "regular", above: 0.55em) = {
  let loc = h.location()
  block(above: above, below: 0pt, link(loc, text(size: size, fill: fill, weight: weight, grid(
    columns: (auto, 1fr, auto), column-gutter: 6pt, align: (left, bottom, right + bottom),
    if title == none { h.body } else { title },
    box(width: 1fr, repeat(gap: 3pt)[.]),
    str(counter(page).at(loc).first()),
  ))))
}
#let contents-title(label, name) = {
  text(fill: link-blue, size: 9pt, weight: "bold", tracking: 0.15em, upper(label))
  v(0.05in, weak: true)
  block(below: 1.4em, text(fill: house-blue, size: 20pt, weight: "bold", name))
}

// The contents at the front of the book: the sections only.
#let book-contents() = context {
  pagebreak(weak: true)
  contents-title("Open Practice Library", "Contents")
  let parts = 0
  for h in query(heading.where(level: 1)).filter(is-section) {
    let title = if is-part(h) {
      parts += 1
      [Part #parts · #section-name(h)]
    } else { section-name(h) }
    contents-entry(h, title: title, size: 12pt, fill: section-fill(h), weight: "bold", above: 1.1em)
  }
}

// The contents of one section, on the page after its title page: its chapters, up to the next section.
#let section-contents() = context {
  pagebreak(weak: true)
  let here-loc = here()
  let own = query(heading.where(level: 1).before(here-loc)).filter(is-section).last()
  contents-title(section-name(own), "Contents")
  for h in query(heading.where(level: 1).after(here-loc)) {
    if is-section(h) { break }
    contents-entry(h)
  }
}
#let header-band = 0.6in

#let pill(name, fill) = box(fill: fill, radius: 99pt, inset: (x: 9pt, y: 5pt),
  text(fill: white, weight: "bold", size: 8pt, tracking: 0.06em, upper(name)))

// The front page: the site's logo, the loop, and the four parts as the coloured labels of the library.
#let cover(title, subtitle, authors, date, rights) = page(margin: 0pt, header: none, footer: none, background: none, numbering: none)[
  #place(top + left, dx: 0.9in, dy: 0.8in, image("assets/cover/opl-logo.png", width: 2.3in))
  #place(top + left, dy: 2.4in, block(width: 100%, inset: (x: 0.9in))[
    #align(center)[
      // The loop picture has white space above and below the loop.
      #image("assets/cover/loop.png", width: 3.8in)
      #v(-0.75in)
      #text(fill: house-blue, size: 38pt, weight: "bold", hyphenate: false)[#title]
      #if subtitle != none {
        v(0.05in)
        text(fill: luma(90), size: 15pt)[#subtitle]
      }
      #v(0.35in)
      #stack(dir: ltr, spacing: 8pt, ..part-colors.pairs().map(((name, fill)) => pill(name, fill)))
    ]
  ])
  #place(bottom + left, block(width: 100%, height: 1.3in, fill: gradient.linear(house-blue, rgb("#1d5a94"), angle: 45deg),
    inset: (x: 0.9in, y: 0.45in))[
    #set text(fill: white, size: 10pt)
    #grid(columns: (1fr, auto), align: (left + horizon, right + horizon),
      text(weight: "bold", size: 11pt)[#authors.map(a => a.name).join(", ")],
      [#if rights != none [#rights] #if date != none [· #date]],
    )
  ])
]

#let conf(
  title: none,
  subtitle: none,
  authors: (),
  keywords: (),
  date: none,
  abstract-title: none,
  abstract: none,
  thanks: none,
  cols: 1,
  margin: (x: 1in, y: 1in),
  paper: "us-letter",
  lang: "en",
  region: "US",
  rights: none,
  // A sans serif font, as on the site (system-ui); DejaVu Sans is what the site shows on Linux.
  font: ("DejaVu Sans", "Liberation Sans"),
  fontsize: 10pt,
  mathfont: none,
  codefont: none,
  linestretch: 1,
  sectionnumbering: none,
  linkcolor: link-blue,
  citecolor: none,
  filecolor: none,
  pagenumbering: "1",
  doc,
) = {
  set document(
    title: title,
    keywords: keywords,
  )
  set document(
    author: authors.map(author => content-to-string(author.name)).join(", ", last: " & "),
  ) if authors != none and authors != ()
  set page(
    paper: paper,
    margin: margin,
    numbering: pagenumbering,
    columns: cols,
    // A band in the colour of the section across the top of each page, with the section on the left and
    // the practice (or other chapter) on the right, except on the page where that practice starts.
    // A part's own title page has no band.
    header-ascent: margin.y - header-band + 0.22in,
    header: context {
      let page-here = here().page()
      if starts-section(page-here) { return }
      let chapters = query(heading.where(level: 1))
      let section = section-at(page-here)
      let starts-here = chapters.any(h => h.location().page() == page-here)
      let before = chapters.filter(h => h.location().page() < page-here)
      set text(size: 0.8em, fill: white)
      grid(columns: (auto, 1fr), column-gutter: 2em,
        align(left, strong(section.name)),
        align(right, if not starts-here and before.len() > 0 and not is-section(before.last()) {
          content-to-string(before.last().body)
        }),
      )
    },
    background: context {
      let page-here = here().page()
      if starts-section(page-here) { return }
      place(top + left, rect(width: 100%, height: header-band, fill: section-at(page-here).fill))
    },
  )

  set par(
    justify: false,
    leading: linestretch * 0.45em,
    spacing: 0.8em
  )
  set text(lang: lang,
    region: region,
    size: fontsize)

  set text(font: font) if font != none
  show math.equation: set text(font: mathfont) if mathfont != none
  show raw: set text(font: codefont) if codefont != none

  set heading(numbering: sectionnumbering)

  show heading: set text(fill: house-blue)
  show heading.where(level: 1): set text(size: 20pt)
  show heading.where(level: 1): set block(below: 1.1em)
  show heading.where(level: 2): set text(size: 13pt)

  // Each chapter (a practice, a part, a blog post) starts on a new page; the rest of the page before it stays blank.
  // A weak break adds no empty page when a chapter already starts at the top.
  // A part ("Part: Foundation") gets a title page: the top of the page in the colour of that part of the loop,
  // with its number and name, and its introduction below.
  show heading.where(level: 1): it => {
    pagebreak(weak: true)
    if is-section(it) {
      if is-part(it) { part-number.step() }
      place(top + left, dx: -margin.x, dy: -margin.y,
        block(width: 100% + 2 * margin.x, height: 5.2in, fill: section-fill(it),
          inset: (x: margin.x, top: margin.y))[
          #align(top + left)[
            #text(fill: white, size: 12pt, weight: "bold", tracking: 0.15em)[#if is-part(it) [PART #context part-number.display()] else [SECTION]]
            #v(0.1in)
            #text(fill: white, size: 46pt, weight: "bold")[#section-name(it)]
          ]
        ])
      v(5.2in - margin.y + 0.4in)
    } else {
      it
    }
  }

  show link: set text(fill: linkcolor) if linkcolor != none
  show ref: set text(fill: rgb(content-to-string(citecolor))) if citecolor != none
  show link: this => {
    if filecolor != none and type(this.dest) == label {
      text(this, fill: rgb(content-to-string(filecolor)))
    } else {
      text(this)
    }
  }

  if title != none {
    cover(title, subtitle, authors, date, rights)
  }
  doc
}

$if(smart)$
$else$
#set smartquote(enabled: false)
$endif$

$for(header-includes)$
$header-includes$
$endfor$

#show: doc => conf(
$if(title)$
  title: [$title$],
$endif$
$if(subtitle)$
  subtitle: [$subtitle$],
$endif$
$if(author)$
  authors: (
$for(author)$
$if(author.name)$
    ( name: [$author.name$],
      affiliation: [$author.affiliation$],
      email: [$author.email$] ),
$else$
    ( name: [$author$],
      affiliation: "",
      email: "" ),
$endif$
$endfor$
  ),
$endif$
$if(keywords)$
  keywords: ($for(keywords)$$keywords$$sep$,$endfor$),
$endif$
$if(date)$
  date: [$date$],
$endif$
$if(lang)$
  lang: "$lang$",
$endif$
$if(region)$
  region: "$region$",
$endif$
$if(rights)$
  rights: [$rights$],
$endif$
$if(abstract-title)$
  abstract-title: [$abstract-title$],
$endif$
$if(abstract)$
  abstract: [$abstract$],
$endif$
$if(thanks)$
  thanks: [$thanks$],
$endif$
$if(margin)$
  margin: ($for(margin/pairs)$$margin.key$: $margin.value$,$endfor$),
$endif$
$if(papersize)$
  paper: "$papersize$",
$endif$
$if(mainfont)$
  font: ("$mainfont$",),
$endif$
$if(fontsize)$
  fontsize: $fontsize$,
$endif$
$if(mathfont)$
  mathfont: ($for(mathfont)$"$mathfont$",$endfor$),
$endif$
$if(codefont)$
  codefont: ($for(codefont)$"$codefont$",$endfor$),
$endif$
$if(linestretch)$
  linestretch: $linestretch$,
$endif$
$if(section-numbering)$
  sectionnumbering: "$section-numbering$",
$endif$
  pagenumbering: $if(page-numbering)$"$page-numbering$"$else$none$endif$,
$if(linkcolor)$
  linkcolor: [$linkcolor$],
$endif$
$if(citecolor)$
  citecolor: [$citecolor$],
$endif$
$if(filecolor)$
  filecolor: [$filecolor$],
$endif$
  cols: $if(columns)$$columns$$else$1$endif$,
  doc,
)

$for(include-before)$
$include-before$
$endfor$

$if(toc)$
#book-contents()
$endif$

$body$

$for(include-after)$

$include-after$
$endfor$
