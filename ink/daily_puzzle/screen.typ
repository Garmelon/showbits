#import "../prelude.typ": *
#show: set-page

#set align(center + horizon)
#set text(size: 32pt)

#let unit = 64pt
#let margin = 4pt
#let radius = 16pt
#let stroke = none; // 2pt + black;

#let cell(
  t: false,
  tr: false,
  r: false,
  br: false,
  b: false,
  bl: false,
  l: false,
  tl: false,
) = box(
  width: unit,
  height: unit,
  inset: (
    top: if t { 0pt } else { margin },
    bottom: if b { 0pt } else { margin },
    left: if l { 0pt } else { margin },
    right: if r { 0pt } else { margin },
  ),
  {
    rect(
      width: 100%,
      height: 100%,
      stroke: (
        top: if t { none } else { stroke },
        bottom: if b { none } else { stroke },
        left: if l { none } else { stroke },
        right: if r { none } else { stroke },
      ),
      fill: red,
      radius: (
        top-left: if t or l { 0pt } else { radius },
        bottom-left: if b or l { 0pt } else { radius },
        top-right: if t or r { 0pt } else { radius },
        bottom-right: if b or r { 0pt } else { radius },
      ),
    )
    if t and r and not tr {
      place(top + right, rect(
        width: margin,
        height: margin,
        stroke: (bottom: stroke, left: stroke),
        fill: white,
      ))
    }
    if b and r and not br {
      place(bottom + right, rect(
        width: margin,
        height: margin,
        stroke: (top: stroke, left: stroke),
        fill: white,
      ))
    }
    if b and l and not bl {
      place(bottom + left, rect(
        width: margin,
        height: margin,
        stroke: (top: stroke, right: stroke),
        fill: white,
      ))
    }
    if t and l and not tl {
      place(top + left, rect(
        width: margin,
        height: margin,
        stroke: (bottom: stroke, right: stroke),
        fill: white,
      ))
    }
  },
)

#let pieces = json("solution.json")

#let piece-at(x, y) = {
  if x < 0 or y < 0 { return none }
  let row = pieces.at(y, default: none)
  if row == none { return none }
  return row.at(x, default: none)
}

#let cell-at(x, y, text: none) = {
  let piece = piece-at(x, y)
  if piece == none { return text }
  cell(
    t: piece == piece-at(x, y - 1),
    tr: piece == piece-at(x + 1, y - 1),
    r: piece == piece-at(x + 1, y),
    br: piece == piece-at(x + 1, y + 1),
    b: piece == piece-at(x, y + 1),
    bl: piece == piece-at(x - 1, y + 1),
    l: piece == piece-at(x - 1, y),
    tl: piece == piece-at(x - 1, y - 1),
  )
}

#let months = (
  ("Jan", "Feb", "Mar", "Apr", "May", "Jun"),
  ("Jul", "Aug", "Sep", "Oct", "Nov", "Dec"),
)

#grid(
  columns: (unit,) * 7,
  rows: (unit,) * 7,
  ..for (y, r) in months.enumerate() {
    for (x, m) in r.enumerate() {
      (cell-at(x, y, text: m),)
    }
    ([],)
  },
  ..for y in range(5) {
    for x in range(7) {
      let day = y * 7 + x + 1
      if day > 31 { continue }
      (cell-at(x, y + 2, text: str(day)),)
    }
  }
)
