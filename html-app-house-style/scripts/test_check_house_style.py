"""Tests for check_house_style.py. Run: python -I -X utf8 test_check_house_style.py  (prints "all N tests passed").

Each case builds a page from references/house-style.css plus GlyphGarage's teal accent, changes one thing, and
checks the exit code: 0 = follows the house style, 1 = fault found, 2 = cannot read.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "check_house_style.py"
CSS = (HERE.parent / "references" / "house-style.css").read_text(encoding="utf-8")
LIGHT = "--accent: #0f766e; --accent-2: #115e59; --accent-soft: rgba(15, 118, 110, .09); --accent-text: #ffffff; --accent-ring: rgba(15, 118, 110, .3);"
DARK = "--accent: #2dd4bf; --accent-2: #14b8a6; --accent-soft: rgba(45, 212, 191, .12); --accent-text: #04201d; --accent-ring: rgba(45, 212, 191, .35);"


# The top bar and build info of a built page (sections 4 and 6), as GlyphGarage's build writes them.
INFO = '{"built":"2026-12-03","commit":"a28f4d1","version":""}'
BAR = ('<div class="brand-name">App</div><div class="brand-sub" id="ver"></div>'
       '<button>About and licences</button>'
       "<script>const BUILD = /*INFO*/;ver.textContent = BUILD.version || ('dev build ' + BUILD.commit);</script>")


# Every app opens dark until the user chooses light (owner, 2026-12-08): data-theme="dark" on <html> in the markup.
HTML = '<!doctype html><html lang="en-GB" data-theme="dark">'
SET_L = "--accent: #a21caf; --accent-2: #86198f; --accent-soft: rgba(162, 28, 175, .1); --accent-text: #ffffff; --accent-ring: rgba(162, 28, 175, .3);"
SET_D = "--accent: #e879f9; --accent-2: #f0abfc; --accent-soft: rgba(232, 121, 249, .12); --accent-text: #1a0520; --accent-ring: rgba(232, 121, 249, .35);"
SET = ('\n:root[data-accent="fuchsia"] {{ {l} }}\n@media (prefers-color-scheme: dark) {{ :root[data-accent="fuchsia"]:not([data-theme="light"]) {{ {d} }} }}'
       '\n:root[data-accent="fuchsia"][data-theme="dark"] {{ {c} }}')


def page(css=CSS, light=LIGHT, dark=DARK, chosen=DARK, media=True, bar=BAR, info=INFO, html=HTML):
    auto = f':root:not([data-theme="light"]) {{ {dark} }}'
    auto = f"@media (prefers-color-scheme: dark) {{ {auto} }}" if media else auto
    style = f'<style>{css}\n:root {{ {light} }}\n{auto}\n:root[data-theme="dark"] {{ {chosen} }}</style>'
    return html + style + bar.replace("/*INFO*/", info)


CASES = [
    ("teal page follows the house style", page(), 0),
    ("page that follows Windows instead of opening dark", page(html='<!doctype html><html lang="en-GB">'), 1),
    ("page that opens light", page(html="<!doctype html><html data-theme='light' lang='en'>"), 1),
    ("data-theme dark in single quotes, other attributes first", page(html="<html lang='en-GB' class='x' data-theme='dark'>"), 0),
    ("3-digit hex, 0.09 and .090 are the same", page(css=CSS.replace("--panel: #ffffff;", "--panel: #FFF;")
                                                     .replace("rgba(16, 24, 40, .09)", "rgba(16, 24, 40, 0.090)")), 0),
    ("last value without a semicolon", page(css=CSS.replace("--data: #6b7789;\n}\n}", "--data: #6b7789\n}\n}")), 0),
    ("white and the space form of rgb()", page(light=LIGHT.replace("#ffffff", "white").replace("rgba(15, 118, 110, .3)", "rgb(15 118 110 / 30%)")), 0),
    ("changed shared token", page(css=CSS.replace("--bg: #f5f6f8;", "--bg: #f5f6f9;")), 1),
    ("missing shared token", page(css=CSS.replace("  --radius: 14px;\n", "")), 1),
    ("missing accent token in a dark block", page(chosen=DARK.replace("--accent-ring: rgba(45, 212, 191, .35);", "")), 1),
    ("accent differs between the dark blocks", page(chosen=DARK.replace("#2dd4bf", "#5eead4")), 1),
    ("accent with low contrast", page(light=LIGHT.replace("#0f766e", "#5eead4")), 1),
    ("missing field border token", page(css=CSS.replace("--field-line: #646e80;", "")), 1),
    ("dark block outside its @media", page(css=CSS.replace("@media (prefers-color-scheme: dark) {", "/* no media */", 1)
                                           .replace("--data: #6b7789;\n}\n}", "--data: #6b7789;\n}"), media=False), 1),
    # Extra accent sets (components.md "Colour choice", OmniKit 2026-12-30): each set is checked like the main accent.
    ("good accent set", page(css=CSS + SET.format(l=SET_L, d=SET_D, c=SET_D)), 0),
    ("accent set missing a token in light", page(css=CSS + SET.format(l=SET_L.replace("--accent-ring: rgba(162, 28, 175, .3);", ""), d=SET_D, c=SET_D)), 1),
    ("accent set differs between the dark blocks", page(css=CSS + SET.format(l=SET_L, d=SET_D, c=SET_D.replace("#e879f9", "#f0abfc"))), 1),
    ("accent set with low contrast", page(css=CSS + SET.format(l=SET_L.replace("#a21caf", "#e879f9"), d=SET_D, c=SET_D)), 1),
    ("accent set with its chosen-dark block inside the dark media", page(css=CSS + '\n:root[data-accent="fuchsia"] { ' + SET_L + " }"
                                                    + '\n@media (prefers-color-scheme: dark) { :root[data-accent="fuchsia"]:not([data-theme="light"]) { ' + SET_D
                                                    + ' } :root[data-accent="fuchsia"][data-theme="dark"] { ' + SET_D + " } }"), 1),
    ("accent set without its dark media block", page(css=CSS + SET.format(l=SET_L, d=SET_D, c=SET_D).split("@media")[0]
                                                    + ':root[data-accent="fuchsia"][data-theme="dark"] { ' + SET_D + " }"), 1),
    # Sections 4 and 6: version and top bar.
    ("release version v2026.12.03-2", page(info=INFO.replace('"version":""', '"version":"v2026.12.03-2"')), 0),
    ("commit local outside a git repo", page(info=INFO.replace("a28f4d1", "local")), 0),
    ("source page with a build marker", page(info="/*__BUILD_INFO__*/null"), 0),
    ("no version line under the name", page(bar=BAR.replace("brand-sub", "brand-x")), 1),
    ("no dev build text", page(bar=BAR.replace("dev build ", "")), 1),
    ("no About and licences", page(bar=BAR.replace("About and licences", "About")), 1),
    ("no build info and no marker", page(info="null"), 1),
    ("commit that is not a git commit", page(info=INFO.replace("a28f4d1", "source")), 1),
    ("version that is not a date tag", page(info=INFO.replace('"version":""', '"version":"1.2.0"')), 1),
    ("build info without a version", page(info='{"built":"2026-12-03","commit":"a28f4d1"}'), 1),
]


def run_full(path, *extra):
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(CHECK), str(path), *extra],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout


def run(path):
    return run_full(path)[0]


# components.md "Paste-back box": the CSS and markup of PromptPrism's Online chat box, in short.
CHAT_CSS = ("\n.chat-steps > li { background: var(--panel-2); border-radius: 10px; }"
            "\n@media (forced-colors: active) { .chat-steps > li { border: 1px solid CanvasText; } }")
CHAT_HTML = ('<script>const b = `<div class="chat-wait" role="group" aria-labelledby="chat-h"><h3 id="chat-h">Waiting</h3>'
             '<ol class="chat-steps"><li data-n="1">Ask</li></ol></div>`;</script>')
# components.md "Score bars": the CSS and markup of PromptPrism's Optimise score, in short.
BARS_CSS = ("\n.sc .bar { height: 8px; background: var(--sunken); }\n.sc .bar i { display: block; background: var(--accent); }"
            "\n@media (forced-colors: active) { .sc .bar { border: 1px solid CanvasText; } .sc .bar i { forced-color-adjust: none; background: Highlight; } }")
BARS_HTML = ('<ul class="sc"><li><span class="bar" role="img" aria-label="64 of 100"><i style="width:64%"></i></span></li></ul>'
             '<script>const b = (n) => `<span class="bar" role="img" aria-label="${n} of 100"><i></i></span>`;</script>')

# (name, page, expected exit code, WARNING expected in the output)
WARNING_CASES = [
    ("page with the [hidden] rule: no warning", page(), 0, False),
    ("page without the [hidden] rule: warning, still exit 0",
     page(css=CSS.replace("[hidden] { display: none !important; }", "")), 0, True),
    # components.md "Commands": the code of a command line wraps (new 2026-12-04: a warning first, ship-check rule 5)
    ("command line that wraps: no warning", page(css=CSS + "\n.cmd { display: flex; }\n.cmd code { flex: 1; overflow-wrap: anywhere; }"), 0, False),
    ("command line wraps in a second rule: no warning", page(css=CSS + "\n.cmd code { flex: 1; }\n.x, .cmd code { overflow-wrap:anywhere }"), 0, False),
    ("other code rules are not command lines: no warning", page(css=CSS + "\n.cmdx code, .card code { white-space: nowrap; }"), 0, False),
    ("command line inside @media that wraps: no warning", page(css=CSS + "\n@media (min-width: 1px) { .foo .cmd code { overflow-wrap: anywhere } }"), 0, False),
    # components.md "Narrow window and zoom" and "Segment buttons" (new 2026-12-05, PromptPrism V4-1 / VG-2)
    ("body min-width with html overflow-x auto: no warning",
     page(css=CSS + "\nhtml { overflow-x: auto; overflow-y: hidden; }\nbody { overflow: hidden; min-width: 960px; }"), 0, False),
    ("min-width on other elements only: no warning", page(css=CSS + "\n.card, .body { min-width: 960px; }\n.x body { min-width: 1px }"), 0, False),
    ("body min-width 0: no warning", page(css=CSS + "\nbody { min-width: 0; }\n.x { min-width: 0px }"), 0, False),
    ("overflow shorthand or :root: no warning",
     page(css=CSS + "\nhtml { overflow: auto hidden }\nbody { min-width: 960px }") + "<style>:root{overflow-x:scroll}</style>", 0, False),
    ("segment look-alikes: no warning",
     page(css=CSS + '\n.seg-w[aria-pressed=true]{background:var(--accent)}\n.seg button:not([aria-pressed="true"]){background:var(--accent)}'
                    '\n.seg button[aria-pressed="true"]{--seg-background:var(--accent)}'), 0, False),
    # components.md "Focus ring on the page note" (new 2026-12-11, LensLoom 29, the user's choice B)
    ("hidden h1 and page note with the focus ring: no warning",
     page(css=CSS + "\n.page-note { padding: 14px 20px; }\n.view:has(> h1:focus-visible) > .page-note { outline: 2px solid var(--accent); outline-offset: 2px; }")
     + '<section class="view"><h1 class="sr-only" tabindex="-1">Start</h1><div class="page-note"></div></section>', 0, False),
    ("page note without a focusable h1: no warning",
     page(css=CSS + "\n.page-note { padding: 14px 20px; }") + '<section class="view"><h1>Start</h1><div class="page-note"></div></section>', 0, False),
    ("focusable h1 without a page note: no warning",
     page() + '<section class="view"><h1 class="sr-only" tabindex="-1">Start</h1></section>', 0, False),
    ("h1 focused from script with a good ring (longhands, comma inside :has): no warning",
     page(css=CSS + "\n.page-note { padding: 14px 20px; }\n.pg:has(> h1:focus-visible, > h2:focus-visible) > .page-note { outline-style: solid; outline-width: 2px; outline-color: var(--accent); }")
     + "<script>const h = $('[data-view=\"isos\"] h1'); if (h) { h.tabIndex = -1; h.focus(); }</script>", 0, False),
    ("a visible h1 with tabindex -1 (search title) next to a page note: no warning",
     page(css=CSS + "\n.page-note { padding: 14px 20px; }") + '<div class="page-note"></div><h1 id="searchTitle" tabindex="-1"></h1>', 0, False),
    ("only .page-note-why, a .card-h1 and tabindex -10: no warning",
     page(css=CSS + "\n.page-note-why { padding: 4px; }") + '<h1 class="sr-only" tabindex="-10">X</h1>'
     + "<script>t = card.querySelector('.card-h1'); btn.tabIndex = -1;</script>", 0, False),
    ("pressed segment button with the soft accent: no warning",
     page(css=CSS + '\n.seg button[aria-pressed="true"] { background: var(--accent-soft); color: var(--accent); }\n.menu .x[aria-pressed="true"] { background: var(--accent); }'), 0, False),
    # house-style.css "Windows contrast themes" (new 2026-12-04, a warning first): the app's own rules in a second
    # block are fine, and an app without any contrast block is not warned yet
    ("contrast block plus own rules in a second block: no warning", page(css=CSS + "\n@media (forced-colors: active) { .dot { forced-color-adjust: none; } }"), 0, False),
    ("no contrast block at all: no warning", page(css=CSS.replace("@media (forced-colors: active)", "@media (forced-colors: none-here)")), 0, False),
    ("only the app's own contrast rules (not taken over yet): no warning",
     page(css=CSS.replace("@media (forced-colors: active)", "@media (forced-colors: none-here)") + "\n@media (forced-colors: active) { .po-dot { forced-color-adjust: none; } }"), 0, False),
    ("the shared block without spaces and in other case: no warning",
     page(css=CSS.replace("kbd, .card, .menu, dialog.dlg, .seg, .step, .chip, .toast, .ai-box, .ck-row, .tag { border: 1px solid CanvasText; }",
                          "kbd,.card,.menu,dialog.dlg,.seg,.step,.chip,.toast,.ai-box,.ck-row,.tag{border:1px solid canvastext}")), 0, False),
    # components.md "AI advice in tools" (new 2026-12-04, a warning first): the waiting line with the seconds is not
    # a live region; the page's announcer speaks the start and the end once
    ("waiting line that is not live: no warning", page() + '<p class="ai-busy" id="aaBusy" hidden></p>', 0, False),
    ("live region that is not a waiting line: no warning", page() + '<p class="ai-meta" aria-live="polite"></p><p class="ai-busyx" aria-live="polite"></p>', 0, False),
    ("look-alike attributes, words in a value, a comment: no warning",
     page() + '<p class="ai-busy" data-role="status"></p><p data-class="ai-busy" aria-live="polite"></p>'
              '<p class="ai-busy" title="role=status means live" aria-label="the aria-live=polite thing"></p>'
              '<!-- <p class="ai-busy" aria-live="polite"> -->', 0, False),
    # components.md "Diagrams" (new 2026-12-05, GlyphGarage Network basics, a warning first): a picture has a name,
    # and its parts take colours from tokens through classes
    ("named pictures, token colours, icons: no warning",
     page() + '<svg role="img" aria-labelledby="p1-t p1-d"><title id="p1-t">A</title><rect class="node" fill="none"/></svg>'
              '<svg role="img" aria-label="Plug"><path stroke="currentColor" fill="var(--wire-o)"/></svg>'
              '<svg aria-hidden="true"><path d="M0 0" stroke="currentColor"/></svg><div style="color:#123456" data-fill="#fff"></div>'
              '<!-- <svg role="img"><rect fill="#ff0000"/></svg> -->', 0, False),
    ("a picture built in a template string: no warning",
     page() + '<script>const f = (id, w) => `<svg class="nbg" width="${w}" role="img" aria-labelledby="${id}-t ${id}-d"><rect class="v${w}"/></svg>`;</script>', 0, False),
    ("picture outlines in --field-line, faint lines outside pictures: no warning",
     page(css=CSS + "\nsvg.nbg .node { stroke: var(--field-line); stroke-width: 1.5; }\n.tp-ring .bg { stroke: var(--line-2); }"
                    "\nsvg.nbg .row { fill: var(--line-2); --stroke: var(--line); }"), 0, False),
    # components.md "Two-level tabs …" (new 2026-12-05, GG 56, a warning first): the two jump bar labels
    ("jump bars 'On this tab:' and 'On this topic:', a template string, other navs: no warning",
     page() + '<nav class="nbg-jump" aria-label="On this tab"><span class="t">On this tab:</span><button>A</button></nav>'
              '<script>const j = `<nav class="nbg-jump" aria-label="On this topic"><span class="t">On this topic:</span>${x}</nav>`;</script>'
              '<nav aria-label="Main"><span>Menu</span></nav><!-- <nav aria-label="On this page"><span>On this page:</span></nav> -->', 0, False),
    # components.md "A group row that does not fit" (new 2026-12-06, GG 61, a warning first): the row wraps
    ("group row with its wrap rule: no warning",
     page(css=CSS + "\n.nbg-grps { flex-wrap: wrap; overflow-x: visible; width: fit-content; }")
     + '<div class="seg nbg-tabs nbg-grps" role="tablist" aria-label="Topics"><button role="tab">1 Start</button></div>', 0, False),
    # components.md "Score bars" (new 2026-12-12, PromptPrism Optimise, a warning first)
    ("score bars with the accent fill, contrast rules and names (also in a template string): no warning",
     page(css=CSS + BARS_CSS) + BARS_HTML, 0, False),
    ("a tool bar (.bar without a fill inside) next to score bars: no warning (OmniKit, 2026-12-20)",
     page(css=CSS + BARS_CSS) + BARS_HTML + '<div class="bar"><div class="tabs" role="tablist" aria-label="View"></div></div>', 0, False),
    # components.md "Paste-back box" (new 2026-12-12, PromptPrism Online chat, a warning first)
    ("paste-back box named by its heading, steps with a contrast-theme border (in a template string): no warning",
     page(css=CSS + CHAT_CSS) + CHAT_HTML, 0, False),
    # components.md "Version tabs row" (new 2026-12-12, PromptPrism Refine, a warning first)
    ("rows of tabs named by aria-label, aria-labelledby or a template value: no warning",
     page() + '<div role="tablist" aria-label="Versions"></div><div role="tablist" aria-labelledby="h1"></div><script>const t = `<div class="tabs" role="tablist" aria-label="About version ${n}">`;</script>', 0, False),
    ("no paste-back box (a .chat-wait-x class, no contrast rule): no warning",
     page(css=CSS) + '<div class="chat-wait-x"></div>', 0, False),
    ("class bar without a fill rule (other apps' bars), .progress-bar i: no warning",
     page(css=CSS + "\n.progress-bar i { background: var(--tight); }") + '<div class="bar"></div><span class="tag bar">x</span>', 0, False),
]

# (name, page, expected exit code, text the output must contain): the contrast rule itself, not only the token match.
# A faint value also differs from the reference, so the exit code alone proves nothing: the output must name the
# contrast fault, which only the contrast check writes.
FAINT = CSS.replace("--field-line: #7a8493;", "--field-line: #cfd2d7;")
OUTPUT_CASES = [
    ("field border at 3:1 or more is measured", page(), 0, "light: --field-line on --sunken = 3.40:1"),
    ("field border too faint fails on contrast", page(css=FAINT), 1, "light: --field-line on --sunken = 1.36:1 (below 3)"),
    # Accent text on the see-through accent-soft fill, laid over --side, --panel and --panel-2 (2026-12-04, BootBay
    # GUI review): teal passes just, BootBay's old light lime (#4d7c0f, soft .1) does not
    ("accent on accent-soft is measured over --panel-2", page(), 0, "light: --accent on --accent-soft over --panel-2 = 4.53:1"),
    ("accent on accent-soft too low fails",
     page(light=LIGHT.replace("#0f766e", "#4d7c0f").replace("rgba(15, 118, 110, .09)", "rgba(77, 124, 15, .1)")), 1,
     "light: --accent on --accent-soft over --side = 4.24:1 (below 4.5)"),
    # A status tag on its see-through -soft fill, over --panel, --panel-2 and --bg (2026-12-05, BootBay review): the
    # shared values pass, the old light green and amber do not
    ("status tag on its soft fill is measured over --bg", page(), 0, "light: --perfect on --perfect-soft over --bg = 4.64:1"),
    ("old light green on its soft fill fails", page(css=CSS.replace("--perfect: #0f763a;", "--perfect: #0f7a3c;")), 1,
     "light: --perfect on --perfect-soft over --bg = 4.40:1 (below 4.5)"),
    ("old light amber on its soft fill fails", page(css=CSS.replace("--marginal: #9f5006;", "--marginal: #a65306;")), 1,
     "light: --marginal on --marginal-soft over --panel-2 = 4.43:1 (below 4.5)"),
    # components.md "Commands": a warning (exit 0) that names the .cmd code rule
    ("command line that does not wrap: warning", page(css=CSS + "\n.cmd code { flex: 1; }"), 0, "WARNING: a .cmd code rule"),
    # house-style.css "Windows contrast themes": the shared forced-colors block, unchanged, when an app has one
    ("contrast block changed: warning that names the rule", page(css=CSS.replace(".toast, .ai-box, .ck-row, .tag {", ".toast {")), 0, "differs from house-style.css in 1 shared rule(s): kbd; .card; .menu"),
    ("a shared rule only inside a nested @media: warning",
     page(css=CSS.replace("  .logo { forced-color-adjust: none; }\n}", "  @media (max-width: 900px) { .logo { forced-color-adjust: none; } }\n}")), 0, "WARNING: the contrast block"),
    ("command line with nowrap: warning", page(css=CSS + "\n.cmd code { overflow-wrap: anywhere; white-space: nowrap }"), 0, "WARNING: a .cmd code rule"),
    ("command line .cmd > code: warning", page(css=CSS + "\n.cmd > code { flex: 1 }"), 0, "WARNING: a .cmd code rule"),
    ("command line div.cmd code in @media: warning", page(css=CSS + "\n@media print { div.cmd code { flex: 1 } }"), 0, "WARNING: a .cmd code rule"),
    # components.md "AI advice in tools": a live waiting line reads its seconds every second
    ("live waiting line: warning", page() + '<p class="ai-busy" id="rvBusy" aria-live="polite" hidden></p>', 0, "WARNING: a waiting line (.ai-busy) is a live region"),
    ("waiting line with role=status: warning", page() + "<p role='status' class='hint ai-busy'></p>", 0, "WARNING: a waiting line (.ai-busy) is a live region"),
    ("upper case and a > in a value: warning", page() + '<p CLASS="ai-busy" title="a > b" ARIA-LIVE="Polite"></p>', 0, "is a live region (1x)"),
    ("a role list and an output element: warning", page() + '<p class="ai-busy" role="region status"></p><output class="ai-busy"></output>', 0, "is a live region (2x)"),
    # components.md "Diagrams": a picture without a name, and hex colours in SVG parts
    ("picture without a name: warning", page() + '<svg role="img" width="10"><rect class="node"/></svg><SVG ROLE="IMG" aria-label=""></SVG>', 0,
     'WARNING: a picture (svg role="img") without aria-label or aria-labelledby (2x)'),
    ("hex colours in SVG parts: warning", page() + "<svg role='img' aria-label='A'><rect fill='#e46f12'/><path STROKE=\"#FFF\"/><stop stop-color=\"#0f766e80\"/><text fill=\"red\"/></svg>", 0,
     "WARNING: an SVG part with a hex colour in fill, stroke or stop-color (3x)"),
    # components.md "Diagrams" (owner's choice A, 2026-12-05): picture outlines use --field-line, not --line/--line-2
    ("faint picture outlines: warning",
     page(css=CSS + "\nsvg.nbg .node { fill: var(--panel-2); stroke: var(--line-2); }\nsvg.nbg .mtbl{stroke:var(--line)}"
                    "\n@media (prefers-color-scheme: dark) { svg.nbg .hdr { stroke : var( --line-2 ) } }"), 0,
     "WARNING: a picture outline (svg.<class> rule) with stroke --line or --line-2 (3x)"),
    # components.md "Two-level tabs …" (GG 56): another name, or a visible label that differs from the name
    ("jump bar with another name or label: warning",
     page() + '<nav class="j" aria-label="On this page"><span class="t">On this page:</span></nav>'
              "<NAV ARIA-LABEL='On this topic'><span class='t'>On this tab:</span></NAV>"
              '<nav aria-label="On this tab"> <span class="t">On this tab</span></nav>', 0,
     'WARNING: a jump bar label (3x)'),
    # components.md "A group row that does not fit" (GG 61): a group row whose CSS does not let it wrap
    ("group row without a wrap rule: warning",
     page(css=CSS + "\n.nbg-tabs { flex-wrap: nowrap; overflow-x: auto; }")
     + '<div class="seg nbg-tabs nbg-grps" role="tablist"><button role="tab">1 Start</button></div>', 0,
     "WARNING: a group row (.nbg-grps) without a CSS rule .nbg-grps { flex-wrap: wrap }"),
    # components.md "Narrow window and zoom" (PromptPrism V4-1): a body min-width without a scrollbar on html
    ("body min-width without html overflow-x: warning", page(css=CSS + "\nbody { display: flex; overflow: hidden; min-width: 960px; }"), 0,
     "WARNING: body has a min-width but html has no overflow-x: auto"),
    ("html, body min-width and html overflow hidden: warning",
     page(css=CSS + "\n/* frame */ html, body { min-width:960px }\nhtml { overflow-x: hidden }"), 0, "WARNING: body has a min-width"),
    # components.md "Segment buttons" (PromptPrism VG-2, the user's choice C): no solid --accent fill when pressed
    ("pressed segment buttons with a solid accent: warning",
     page(css=CSS + '\n.seg button[aria-pressed="true"] { background: var(--accent); color: var(--accent-text); }'
                    "\n@media (prefers-color-scheme: dark) { .x, .seg > button[aria-pressed=true]{background-color:var( --accent )} }"), 0,
     "WARNING: a pressed segment button (.seg or .ca-ang [aria-pressed=true]) with a solid --accent fill (2x)"),
    ("Deg / Rad / Grad and a fallback value: warning",
     page(css=CSS + '\n.ca-ang button[aria-pressed="true"] { background: var(--accent); }\n.seg b[aria-pressed=true]{background:var(--accent, teal)}'), 0,
     "with a solid --accent fill (2x)"),
    ("min-width from a token: warning", page(css=CSS + "\nbody { min-width: var(--page-min); }"), 0, "WARNING: body has a min-width"),
    ("hidden h1 in the markup, page note without a focus ring: warning",
     page(css=CSS + "\n.page-note { padding: 14px 20px; }")
     + '<section class="view"><h1 class="sr-only" tabindex="-1">Start</h1><div class="page-note"></div></section>', 0,
     "WARNING: a hidden page heading takes the focus, but no rule gives the page note a focus ring"),
    ("h1 focused from script (BootBay), the ring rule says outline none: warning",
     page(css=CSS + '\n.page-note { padding: 14px 20px; }\nh1[tabindex="-1"]:focus { outline: none; }\n.view:has(> h1:focus-visible) > .page-note { outline: none; }')
     + "<script>const h = $('[data-view=\"isos\"] h1'); if (h) { h.tabIndex = -1; h.focus(); }</script>", 0,
     "WARNING: a hidden page heading takes the focus"),
    ("tabindex set with setAttribute, ring of 0px or transparent: warning",
     page(css=CSS + "\n.page-note { padding: 14px 20px; }\n.view:has(> h1:focus-visible) > .page-note { outline: 0px solid var(--accent); }\n.v:has(> h1:focus-visible) > .page-note { outline: 2px solid transparent; }")
     + "<script>const h = v.querySelector(\"h1\"); h.setAttribute('tabindex', '-1'); h.focus();</script>", 0,
     "WARNING: a hidden page heading takes the focus"),
    ("ring on the h1 inside the note, or only inside @media: warning",
     page(css=CSS + "\n.page-note h1:focus-visible { outline: 2px solid var(--accent); }\n@media print { .view:has(> h1:focus-visible) > .page-note { outline: 2px solid; } }")
     + '<section class="view"><h1 class="visually-hidden" tabindex="-1">Start</h1><div class="page-note"></div></section>', 0,
     "WARNING: a hidden page heading takes the focus"),
    ("the scrollbar rule only inside @media: warning",
     page(css=CSS + "\n@media (max-width: 1px) { html { overflow-x: auto } }\nbody { min-width: 960px }"), 0, "WARNING: body has a min-width"),
    # components.md "Score bars": a status colour on the fill, no contrast-theme rules, a bar without a name
    ("score bar fill in a status colour: warning",
     page(css=CSS + BARS_CSS + "\n.sc .bar.low > i { background-color: var(--tight); }\n.x, .sc .bar i{background:var( --perfect )}") + BARS_HTML, 0,
     "WARNING: a score bar fill (.bar i) with a status colour (2x)"),
    ("score bars without contrast-theme rules: warning",
     page(css=CSS + "\n.sc .bar i { background: var(--accent); }\n@media (forced-colors: active) { .sc .bar i { background: Highlight; } }") + BARS_HTML, 0,
     "WARNING: score bars (.bar i) without their contrast-theme rules"),
    ("score bars without role img or a name: warning",
     page(css=CSS + BARS_CSS) + '<span class="bar"><i></i></span><span class="bar" role="img" aria-label=""> <i></i></span><span class="x bar" role="img" aria-label="5 of 100"><i></i></span>', 0,
     'WARNING: a score bar (class="bar") without role="img" and an aria-label (2x)'),
    # components.md "Paste-back box": a box without a name, steps without a contrast-theme border
    ("paste-back box without role group or aria-labelledby: warning",
     page(css=CSS + CHAT_CSS) + '<div class="chat-wait"></div><div class="x chat-wait" role="group" aria-labelledby=""></div>' + CHAT_HTML, 0,
     'WARNING: a paste-back box (class="chat-wait") without role="group" and aria-labelledby (2x)'),
    ("paste-back box without the contrast-theme border: warning",
     page(css=CSS + "\n.chat-steps > li { border-radius: 10px; }\n@media (forced-colors: active) { .chat-steps > li { color: CanvasText; } }") + CHAT_HTML, 0,
     "WARNING: a paste-back box without its contrast-theme rule"),
    # components.md "Version tabs row": a row of tabs without a name
    ("rows of tabs without a name (none, an empty one, one in a comment does not count): warning",
     page() + '<div role="tablist"></div><div class="tabs" role=tablist aria-label=""></div><!-- <div role="tablist"></div> --><div role="tablist" aria-label="Fine"></div>', 0,
     'WARNING: a row of tabs (role="tablist") without aria-label or aria-labelledby (2x)'),
]


# (name, README text, expected exit code) for --readme
README_CASES = [
    ("README with Which version do I have?", "# App\n\n### Which version do I have?\n\nA page built on a PC says `dev build`.\n", 0),
    ("README with How to check your version", "## How to check your version\n\nIt says dev build and the commit.\n", 0),
    ("README without a version heading", "# App\n\nA page built on a PC says dev build.\n", 1),
    ("README without dev build", "### Which version do I have?\n\nThe version is under the name.\n", 1),
]


def main():
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, (name, html, want) in enumerate(CASES):
            path = Path(tmp) / f"case{i}.html"
            path.write_text(html, encoding="utf-8")
            got = run(path)
            if got != want:
                failed += 1
                print(f"FAIL {name}: exit {got}, expected {want}")
        for i, (name, html, want, warn) in enumerate(WARNING_CASES):
            path = Path(tmp) / f"warn{i}.html"
            path.write_text(html, encoding="utf-8")
            code, out = run_full(path)
            if code != want or ("WARNING" in out) != warn:
                failed += 1
                print(f"FAIL {name}: exit {code}, warning shown: {'WARNING' in out}")
        for i, (name, html, want, text) in enumerate(OUTPUT_CASES):
            path = Path(tmp) / f"out{i}.html"
            path.write_text(html, encoding="utf-8")
            code, out = run_full(path)
            if code != want or text not in out:
                failed += 1
                print(f"FAIL {name}: exit {code}, '{text}' shown: {text in out}")
        bad = Path(tmp) / "not-utf8.html"
        bad.write_bytes(b"<style>\xff\xfe:root{}</style>")
        if run(bad) != 2:
            failed += 1
            print("FAIL a file that is not UTF-8 must give exit 2")
        if run(Path(tmp) / "missing.html") != 2:
            failed += 1
            print("FAIL a missing file must give exit 2")
        # A page inside a git repo must have a real commit: "local" is only for a build without git.
        repo = Path(tmp) / "repo"
        (repo / ".git").mkdir(parents=True)
        (repo / "dist").mkdir()
        local = repo / "dist" / "app.html"
        local.write_text(page(info=INFO.replace("a28f4d1", "local")), encoding="utf-8")
        code, out = run_full(local)
        if code != 1 or '"local" in a git repo' not in out:
            failed += 1
            print(f"FAIL commit local inside a git repo: exit {code}")
        # A page in a dist folder is a built page: a build marker left in it means the build did not fill it.
        (Path(tmp) / "dist").mkdir()
        unfilled = Path(tmp) / "dist" / "app.html"
        unfilled.write_text(page(info="/*__BUILD_INFO__*/null"), encoding="utf-8")
        code, out = run_full(unfilled)
        if code != 1 or "did not fill" not in out:
            failed += 1
            print(f"FAIL build marker left in a dist page: exit {code}")
        longer = Path(tmp) / "long.html"
        longer.write_text(page(info=INFO.replace("a28f4d1", "a28f4d1b")), encoding="utf-8")
        if run(longer) != 0:
            failed += 1
            print("FAIL an 8-character commit (7 were not unique) must pass")
        good = Path(tmp) / "good.html"
        good.write_text(page(), encoding="utf-8")
        for name, readme, want in README_CASES:
            path = Path(tmp) / "README.md"
            path.write_text(readme, encoding="utf-8")
            code, out = run_full(good, "--readme", str(path))
            if code != want:
                failed += 1
                print(f"FAIL {name}: exit {code}, expected {want}\n{out}")
    total = len(CASES) + len(WARNING_CASES) + len(OUTPUT_CASES) + 5 + len(README_CASES)
    print(f"{total - failed} of {total} tests passed" if failed else f"all {total} tests passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
