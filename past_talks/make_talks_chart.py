"""Build the talks-per-year chart for past_talks/index.html from TalksSinceIStarted.xlsx.

Usage (from the repo root or this folder):
    python3 past_talks/make_talks_chart.py

Writes ../images/Talks<last year>.svg, styled like the page's talk cards:
dark card background, Josefin Sans, and the card colours
(lightskyblue = In Finland, #ff6b81 = International, gold = Keynotes).
In Finland vs International goes by organiser and audience country, not venue:
an online client event for a Finnish audience is In Finland, a foreign online
conference is International.
"""
import base64
import pathlib

import openpyxl

HERE = pathlib.Path(__file__).resolve().parent
XLSX = HERE / "TalksSinceIStarted.xlsx"
FONT = HERE / "JosefinSans-latin.woff2"

BG = "#191919"
GRID = "#333333"
MUTED = "#9a9a9a"
PINK = "#ff6b81"
SERIES = [  # bottom to top: (label, spreadsheet column, colour)
    ("In Finland", 3, "lightskyblue"),
    ("International", 7, PINK),
    ("Keynotes", 11, "gold"),
]


def read_rows():
    ws = openpyxl.load_workbook(XLSX, data_only=True)["Talks"]
    rows = []
    for r in range(3, ws.max_row + 1):
        year = ws.cell(r, 1).value
        if not isinstance(year, int):
            continue
        parts = [int(ws.cell(r, col).value or 0) for _, col, _ in SERIES]
        total = ws.cell(r, 2).value
        rows.append((year, parts, int(total) if total is not None else sum(parts)))
    return rows


def build_svg(rows):
    W, H = 760, 470
    left, right, top, bottom = 62, 24, 160, 60
    pw, ph = W - left - right, H - top - bottom
    peak = max(sum(p) for _, p, _ in rows)
    ymax = ((peak + 9) // 10) * 10
    n = len(rows)
    slot = pw / n
    bw = slot * 0.66
    first, last = rows[0][0], rows[-1][0]
    total = sum(t for _, _, t in rows)

    font = base64.b64encode(FONT.read_bytes()).decode("ascii")
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-label="Talks per year {first}-{last}, {total} in total">',
        "<style>@font-face{font-family:'Josefin Sans';src:url(data:font/woff2;base64,"
        f"{font}) format('woff2');font-weight:100 700;}}"
        "text{font-family:'Josefin Sans',Helvetica,Arial,sans-serif;}</style>",
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        f'<text x="{W/2}" y="52" text-anchor="middle" font-size="34" font-weight="600" fill="{PINK}">Talks over time</text>',
        f'<text x="{W/2}" y="88" text-anchor="middle" font-size="24" fill="white">'
        f'{total} sessions, {first}&#8211;{last}</text>',
    ]

    # legend
    items, x = [], 0
    for label, _, colour in SERIES:
        items.append((x, label, colour))
        x += 30 + len(label) * 11.5 + 28
    lx = (W - (x - 28)) / 2
    for dx, label, colour in items:
        out.append(f'<rect x="{lx+dx:.1f}" y="111" width="16" height="20" rx="5" fill="{colour}"/>')
        out.append(f'<text x="{lx+dx+24:.1f}" y="127" font-size="23" fill="white">{label}</text>')

    # grid and y labels
    for v in range(0, ymax + 1, 10):
        y = top + ph - v / ymax * ph
        out.append(f'<line x1="{left}" x2="{W-right}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{left-10}" y="{y+7:.1f}" text-anchor="end" font-size="21" fill="{MUTED}">{v}</text>')

    # bars
    for i, (year, parts, _) in enumerate(rows):
        x = left + i * slot + (slot - bw) / 2
        y = top + ph
        stack = [(v, c) for v, (_, _, c) in zip(parts, SERIES) if v > 0]
        for k, (v, colour) in enumerate(stack):
            h = v / ymax * ph
            y -= h
            if k == len(stack) - 1:  # round only the top of the bar
                r = min(4, h, bw / 2)
                out.append(
                    f'<path d="M{x:.1f},{y+h:.1f} V{y+r:.1f} Q{x:.1f},{y:.1f} {x+r:.1f},{y:.1f} '
                    f'H{x+bw-r:.1f} Q{x+bw:.1f},{y:.1f} {x+bw:.1f},{y+r:.1f} V{y+h:.1f} Z" fill="{colour}"/>'
                )
            else:
                out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{colour}"/>')
        if i == n - 1:
            out.append(f'<text x="{x+bw/2:.1f}" y="{y-8:.1f}" text-anchor="middle" font-size="22" '
                       f'font-weight="600" fill="white">{sum(parts)}</text>')
        if i == n - 1 or (year % 5 == 0 and last - year >= 3):  # skip a 5-year label that would crowd the last one
            out.append(f'<text x="{x+bw/2:.1f}" y="{top+ph+34}" text-anchor="middle" font-size="21" '
                       f'fill="{MUTED}">{year}</text>')

    out.append("</svg>")
    return "\n".join(out), first, last, total


def main():
    svg, first, last, total = build_svg(read_rows())
    target = HERE.parent / "images" / f"Talks{last}.svg"
    target.write_text(svg, encoding="utf-8")
    print(f"Wrote {target} ({first}-{last}, {total} sessions)")


if __name__ == "__main__":
    main()
