#let width = 880pt
#let height = 528pt

#let white = rgb(255, 255, 255)
#let black = rgb(0, 0, 0)
#let red = rgb(200, 0, 0)

#let set-page(it) = {
  set page(width: width, height: height, margin: 0pt)
  it
}

#let unifont = ("Unifont", "Unifont-JP", "Unifont Upper")
#let unifont-size = 16pt
#let use-unifont(it) = {
  set text(font: unifont, size: unifont-size, fallback: false)
  let leading = 6pt
  let spacing = 10pt + 2 * leading
  set par(leading: leading, spacing: spacing)
  show heading: set text(size: 2 * unifont-size)
  show heading: set block(above: 22pt, below: 12pt)
  it
}

#let ospixelsans = "OS Pixel Sans"
#let ospixelsans-size = 20pt
#let use-ospixelsans(it) = {
  set text(font: ospixelsans, size: ospixelsans-size, fallback: false)
  let leading = 4pt
  let spacing = 7pt + 2 * leading
  set par(leading: leading, spacing: spacing)
  show heading: set text(size: 2 * ospixelsans-size)
  show heading: set block(above: 12pt + leading, below: 6pt + leading)
  it
}
