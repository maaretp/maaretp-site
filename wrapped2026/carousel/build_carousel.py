"""Build the 2026 Wrapped LinkedIn carousel: slides.html and 2026-wrapped-carousel.pdf.

Usage: python3 wrapped2026/carousel/build_carousel.py            (LinkedIn: 1080x1350 PDF + PNGs here)
       python3 wrapped2026/carousel/build_carousel.py --square   (Instagram: 1080x1080 PNGs in instagram/)
Slides are in maaretp-site colours and Josefin Sans.
"""
import base64
import pathlib
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
FONT = pathlib.Path.home() / "Documents/own-code/maaretp-site/past_talks/JosefinSans-latin.woff2"
PINK = "#ff6b81"
TOTAL = 10
SQUARE = "--square" in sys.argv
W, H = (1080, 1080) if SQUARE else (1080, 1350)
OUT = HERE / "instagram" if SQUARE else HERE


def logo(size=44):
    return f'<div class="logo" style="font-size:{size}px">maaret<span>p</span></div>'


def frame(n, body, cls=""):
    return f'''<section class="slide {cls}">
<div class="top">{logo()}<div class="count">{n} / {TOTAL}</div></div>
<div class="body">{body}</div>
<div class="bottom"><span>2026 Wrapped</span><span>{"Swipe →" if n < TOTAL else ""}</span></div>
</section>'''


def stat(n, label, size=150):
    return f'<div class="stat"><div class="num" style="font-size:{size}px">{n}</div><div class="label">{label}</div></div>'


slides = [
    frame(1, f'''
<div class="kicker">My year in testing</div>
<h1 class="cover">2026<br><span>Wrapped</span></h1>
<p class="lead">Talks, clients, conversations, code, and the ideas I kept turning over. Fully automated, deeply human.</p>''', "cover-slide"),

    frame(2, f'''
<h2>On <span>stage</span></h2>
{stat("39", "sessions on 29 unique titles: 3 keynotes, 20 talks and 16 workshops, in 4 countries")}
<ul>
<li>Keynote at PNSQC, Portland</li>
<li>Keynote at Quality Beacon, Copenhagen</li>
<li>Talk #600 in October, from a markdown file and demos</li>
</ul>
<p class="foot">Running total: 620 sessions, 58 keynotes, 30 countries.</p>'''),

    frame(3, f'''
<h2>Helping clients to <span>the service they need</span></h2>
{stat("68", "client organizations helped")}
<div class="split">{stat("10", "paid for my work, up from 7 in 2025", 96)}{stat("58", "benefited directly without paying", 96)}</div>
<p class="lead">A big part of consulting is helping customers find and get to the service they actually need. Not all of it is paid, and it is still some of the most relevant work of my year.</p>'''),

    frame(4, f'''
<h2>Writing in <span>public</span></h2>
{stat("1,467", "posts on Mastodon and LinkedIn, about 113,600 words")}
<div class="split">{stat("37", "blog posts, 31 on my blog and 6 on dev.to", 96)}{stat("2.11M", "views on my blog, all-time", 96)}</div>'''),

    frame(5, f'''
<h2>Building, <span>not just talking</span></h2>
{stat("1,441", "GitHub contributions across 82+ repositories")}
<p class="lead">Capture the Bugs with Ru Cindrea, the Xmas QE-lendar with my team, and an LLM wiki of my public writing since 2009.</p>'''),

    frame(6, f'''
<h2>My <span>go-to</span> people</h2>
{stat("459", "people I had conversations with, 289 of them one to one")}
<p class="lead big">When I paired for results at work, I had my go-to people. My top 10 by one-on-one time: Kristoffer, Herve, Jouni, Aleksandra, Antti, Pirjo, Juuso, Mika, Ulla and Paula.</p>'''),

    frame(7, '''
<h2>Results <span>at work</span></h2>
<div class="cards">
<div class="card"><b>First AI-first delivery in production</b>A one-million-line Java 8 to 21 upgrade.</div>
<div class="card"><b>Client results</b>A 30% saving, two €25k wins from a 10-hour allocation, 9.28/10 feedback.</div>
<div class="card"><b>Performance testing in a week</b>Learned k6 in a day; 56 findings, 17 on load and reliability.</div>
<div class="card"><b>Teaching colleagues and the community</b>About 100 people taught in AI and vibe coding.</div>
</div>'''),

    frame(8, '''
<h2>What I was <span>thinking</span> about</h2>
<ol class="topics">
<li>Task expansion, and role compression</li>
<li>The fixing phase</li>
<li>Contemporary exploratory testing</li>
<li>The results gap</li>
<li>Properties and mutations, made practical</li>
<li>Beyond test cases</li>
<li>Agency</li>
<li>Who keeps the time AI saves?</li>
<li>A second brain, in public</li>
</ol>'''),

    frame(9, '''
<h2>Recognition <span>&amp; life</span></h2>
<ul class="roomy">
<li>“Exceeds expectations”, second year in a row</li>
<li>#8 globally on the luvo100 list</li>
<li>A book publication deal offered</li>
<li>120 books read in 2026</li>
<li>Counting down to my 30th year in testing</li>
</ul>'''),

    frame(10, f'''
<div class="quote">“The testing phase is a typo. It’s the <span>fixing phase</span>.”</div>
<p class="lead">Thank you to everyone I talked with, taught, learned from and built with in 2026.</p>
<div class="kicker">What was your 2026 about?</div>''', "cover-slide"),
]

SQUARE_CSS = f"""
.slide {{ padding: 56px 80px; }}
.body {{ gap: 26px; }}
.count, .bottom {{ font-size: 22px; }}
h1.cover {{ font-size: 170px; }}
h2 {{ font-size: 60px; }}
.kicker {{ font-size: 30px; }}
.lead {{ font-size: 31px; }}
.lead.big {{ font-size: 36px; }}
.foot {{ font-size: 26px; }}
.stat .num {{ zoom: 0.78; }}
.stat .label {{ font-size: 30px; margin-top: 8px; }}
.split .label {{ font-size: 26px; }}
ul, ol {{ font-size: 31px; gap: 8px; }}
ul.roomy {{ font-size: 38px; gap: 20px; }}
ol.topics {{ font-size: 33px; gap: 6px; }}
.cards {{ gap: 16px; }}
.card {{ padding: 20px 30px; font-size: 26px; }}
.card b {{ font-size: 30px; margin-bottom: 4px; }}
.quote {{ font-size: 76px; }}
"""

font = base64.b64encode(FONT.read_bytes()).decode("ascii")
html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>2026 Wrapped carousel</title>
<style>
@font-face {{ font-family: "Josefin Sans"; src: url(data:font/woff2;base64,{font}) format("woff2"); font-weight: 100 700; }}
@page {{ size: {W}px {H}px; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #101010; font-family: "Josefin Sans", sans-serif; color: #fff; }}
.slide {{ width: {W}px; height: {H}px; background: #191919; padding: 72px 88px; display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }}
.cover-slide {{ background: #101010; }}
.top, .bottom {{ display: flex; justify-content: space-between; align-items: center; }}
.logo {{ font-weight: 700; letter-spacing: 1px; color: #fff; }}
span {{ color: {PINK}; }}
.count, .bottom {{ font-size: 26px; color: #b8b8b8; }}
.bottom span {{ color: #b8b8b8; }}
.body {{ flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 44px; }}
h1.cover {{ margin: 0; font-size: 200px; line-height: 0.95; font-weight: 700; letter-spacing: 2px; }}
h2 {{ margin: 0; font-size: 76px; line-height: 1.05; font-weight: 700; }}
.kicker {{ font-size: 36px; color: {PINK}; font-weight: 600; letter-spacing: 1px; }}
.lead {{ margin: 0; font-size: 38px; line-height: 1.4; color: #d8d8d8; }}
.lead.big {{ font-size: 46px; color: #fff; }}
.foot {{ margin: 0; font-size: 32px; color: #b8b8b8; }}
.stat .num {{ font-weight: 700; color: {PINK}; line-height: 1; }}
.stat .label {{ font-size: 36px; line-height: 1.35; color: #e8e8e8; margin-top: 12px; }}
.split {{ display: grid; grid-template-columns: 1fr 1fr; gap: 48px; }}
.split .label {{ font-size: 30px; }}
ul, ol {{ margin: 0; padding-left: 40px; font-size: 38px; line-height: 1.4; color: #e8e8e8; display: flex; flex-direction: column; gap: 14px; }}
ul.roomy {{ font-size: 46px; gap: 30px; }}
ol.topics {{ font-size: 40px; gap: 16px; }}
ol.topics li::marker {{ color: {PINK}; font-weight: 700; }}
.cards {{ display: flex; flex-direction: column; gap: 24px; }}
.card {{ background: #101010; border-radius: 20px; padding: 30px 36px; font-size: 32px; line-height: 1.4; color: #d8d8d8; }}
.card b {{ display: block; color: {PINK}; font-size: 36px; margin-bottom: 6px; }}
.quote {{ font-size: 88px; line-height: 1.12; font-weight: 700; }}
{SQUARE_CSS if SQUARE else ""}
</style></head><body>
{"".join(slides)}
</body></html>'''

OUT.mkdir(exist_ok=True)
out_html = OUT / "slides.html"
out_html.write_text(html, encoding="utf-8")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": W, "height": H})
    page.goto(out_html.as_uri())
    page.wait_for_timeout(300)
    overflow = page.eval_on_selector_all(".body", "els => els.map((e, i) => e.scrollHeight > e.clientHeight + 1 ? i + 1 : 0).filter(Boolean)")
    if overflow:
        print("WARNING: content overflows on slides", overflow)
    if not SQUARE:
        page.pdf(path=str(OUT / "2026-wrapped-carousel.pdf"), width=f"{W}px", height=f"{H}px", print_background=True)
    for i, el in enumerate(page.query_selector_all(".slide"), 1):
        el.screenshot(path=str(OUT / f"slide-{i:02d}.png"))
    browser.close()
print("wrote", out_html, "and PNGs" + ("" if SQUARE else " + PDF"))
