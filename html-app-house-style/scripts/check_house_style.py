"""Check that a standalone HTML app follows the house style.

Usage:
    python -I -X utf8 check_house_style.py <app.html or app.css> [more files ...] [--readme README.md]

For each file it compares the shared tokens with references/house-style.css in three blocks:
  light  = ":root { ... }"
  dark   = ':root:not([data-theme="light"]) { ... }' inside @media (prefers-color-scheme: dark)
  chosen = ':root[data-theme="dark"] { ... }'
A token that is missing or has another value is a fault. Extra tokens of the app are fine.
It also checks the app's own accent tokens: present in all three blocks, the same in both dark blocks, and
contrast 4.5:1 or more (WCAG AA) for --accent on --panel and --bg, --accent-text on --accent, and --accent on
--accent-soft laid over --side, --panel and --panel-2; the status tags (--perfect, --good, --marginal, --tight on their
own -soft fill) laid over --panel, --panel-2 and --bg. Extra accent sets (:root[data-accent="<name>"] in the same three
forms, a colour choice in the app) get the same accent checks, each over the main tokens of its theme.
For an .html file it also checks the rules a script can see in the page (SKILL.md sections 4 and 6): the version
line under the name (class "brand-sub"), the "dev build" text, the "About and licences" item, and the build-info
object of a built page: "built" YYYY-MM-DD, "commit" 7 characters of a git commit ("local" only outside a git repo),
"version" empty or vYYYY.MM.DD(-N). A source page with a build marker (__BUILD_INFO__ or /*BUILD_JSON*/) and no
filled object is fine, except in a folder named dist (there the build must have filled it). --readme checks that the README has a heading "Which version do I have?" (or "How to check
your version") and explains "dev build".
Warnings (exit code stays 0): no general [hidden] rule; a .cmd code rule that does not wrap; a copy of the shared
contrast block (@media (forced-colors: active)) that misses or changes a shared rule (only for an app that has taken
the block over: at least half of its rules); a waiting line (.ai-busy) that is a live region (aria-live polite or
assertive, role status, alert or log, or an <output>); a body with a min-width while html has no overflow-x: auto;
a pressed segment button (.seg [aria-pressed=true]) with a solid --accent fill; a hidden page heading (h1 with
tabindex -1) next to a .page-note without a focus ring on that note (h1:focus-visible ... .page-note { outline }).
Exit code 0 = follows the house style, 1 = faults found (listed), 2 = cannot read a file.
Only the Python standard library is used.
"""
import re
import sys
from pathlib import Path

REFERENCE = Path(__file__).resolve().parent.parent / "references" / "house-style.css"
ACCENT_TOKENS = ["--accent", "--accent-2", "--accent-soft", "--accent-text", "--accent-ring"]
BLOCKS = {
    "light": re.compile(r":root\s*\{([^{}]*)\}"),
    "dark": re.compile(r""":root:not\(\[data-theme=["']light["']\]\)\s*\{([^{}]*)\}"""),
    "chosen": re.compile(r""":root\[data-theme=["']dark["']\]\s*\{([^{}]*)\}"""),
}
# Extra accent sets the user can pick in the app (OmniKit Settings, Colour; components.md "Colour choice"): the same
# three blocks, each for :root[data-accent="<name>"]. Every set is checked like the main accent.
ACCENT_SETS = {
    "light": re.compile(r""":root\[data-accent=["']([\w-]+)["']\]\s*\{([^{}]*)\}"""),
    "dark": re.compile(r""":root\[data-accent=["']([\w-]+)["']\]:not\(\[data-theme=["']light["']\]\)\s*\{([^{}]*)\}"""),
    "chosen": re.compile(r""":root\[data-accent=["']([\w-]+)["']\]\[data-theme=["']dark["']\]\s*\{([^{}]*)\}"""),
}
DARK_MEDIA = re.compile(r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{")
FORCED_MEDIA = re.compile(r"@media\s*\(\s*forced-colors\s*:\s*active\s*\)\s*\{")
DECL = re.compile(r"(--[\w-]+|color-scheme)\s*:\s*([^;]+)(?:;|$)")
NAMED = {"white": "#ffffff", "black": "#000000"}


def css_text(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".html", ".htm"):
        text = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", text, flags=re.S | re.I))
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def short_number(m):
    t = ("%.6f" % float(m.group())).rstrip("0").rstrip(".")
    return t[1:] if t.startswith("0.") else t  # 0.5 = .5 = .50


def norm(value):
    v = re.sub(r"\s+", " ", value.strip().lower())
    v = re.sub(r"\s*([,()/])\s*", r"\1", v)
    v = re.sub(r"#([0-9a-f])([0-9a-f])([0-9a-f])\b", r"#\1\1\2\2\3\3", v)  # #fff = #ffffff
    v = re.sub(r"(?<![\w#])\d*\.\d+", short_number, v)
    return NAMED.get(v, v)


def dark_media_bodies(text, rx=None):
    """The text inside every @media (prefers-color-scheme: dark) { ... } (braces counted); rx: another @media."""
    bodies = []
    for m in (rx or DARK_MEDIA).finditer(text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        bodies.append(text[m.end():i - 1])
    return bodies


def top_rules(body):
    """The (selector, declarations) pairs at the top level of a block body; rules nested in another at-rule
    (@media, @supports) are left out, because they apply only sometimes."""
    out, depth, start, sel = [], 0, 0, ""
    for i, ch in enumerate(body):
        if ch == "{":
            if depth == 0:
                sel, start = body[start:i], i + 1
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                if not sel.strip().startswith("@"):
                    out.append((sel, body[start:i]))
                start = i + 1
    return out


def rule_key(sel, decls):
    """One rule as comparable text: spaces, case and the order of the declarations do not count."""
    s = re.sub(r"\s*([,>+~:!])\s*", r"\1", re.sub(r"\s+", " ", sel.strip().lower()))
    parts = []
    for d in decls.split(";"):
        if ":" in d:
            prop, value = d.split(":", 1)
            parts.append(prop.strip().lower() + ":" + re.sub(r"\s*!\s*important", "!important", norm(value)))
    return s + "{" + ";".join(sorted(parts)) + "}"


def forced_rules(text):
    """The top-level rules inside every @media (forced-colors: active) block, as rule_key() texts."""
    return {rule_key(sel, decls) for body in dark_media_bodies(text, FORCED_MEDIA) for sel, decls in top_rules(body)}


def blocks(text):
    out = {}
    for name, rx in BLOCKS.items():
        # The "follows Windows" dark block only counts inside its @media; outside it, dark would always be on.
        sources = dark_media_bodies(text) if name == "dark" else [text]
        tokens = {}
        for source in sources:
            for body in rx.findall(source):
                for key, value in DECL.findall(body.strip()):
                    tokens[key] = norm(value)
        out[name] = tokens
    return out


def accent_sets(text):
    """{name: {"light"|"dark"|"chosen": tokens}} for every :root[data-accent="<name>"] set (ACCENT_SETS)."""
    out = {}
    dark_bodies = dark_media_bodies(text)
    outside = text
    for body in dark_bodies:  # the light and chosen forms count only outside the system-dark @media (Antigravity 074)
        outside = outside.replace(body, "")
    for block, rx in ACCENT_SETS.items():
        sources = dark_bodies if block == "dark" else [outside]
        for source in sources:
            for name, body in rx.findall(source):
                tokens = out.setdefault(name, {}).setdefault(block, {})
                for key, value in DECL.findall(body.strip()):
                    tokens[key] = norm(value)
    return out


def parse_colour(value, under=(1.0, 1.0, 1.0)):
    """Return (r, g, b) in 0..1; a colour with alpha is laid over `under`."""
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", value)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    m = re.fullmatch(r"rgba?\((.*)\)", value)
    if m:  # rgb(1,2,3) rgba(1,2,3,.5) rgb(1 2 3/.5) rgb(1 2 3/50%)
        parts = [p for p in re.split(r"[\s,/]+", m.group(1)) if p]
        try:
            rgb = [float(p) / 255 for p in parts[:3]]
            a = 1.0 if len(parts) < 4 else (float(parts[3][:-1]) / 100 if parts[3].endswith("%") else float(parts[3]))
        except ValueError:
            return None
        if len(parts) not in (3, 4):
            return None
        return tuple(a * c + (1 - a) * u for c, u in zip(rgb, under))
    return None


def contrast(fg, bg):
    def lum(c):
        lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    a, b = sorted((lum(fg), lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


HIDDEN_RULE = re.compile(r"(^|[\s}])\[hidden\]\s*\{\s*display\s*:\s*none\s*!\s*important")
CSS_RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")
CMD_CODE = re.compile(r"(^|[\s,>])[\w-]*\.cmd\s*>?\s*code\b")
WRAPS = re.compile(r"overflow-wrap\s*:\s*anywhere")
NOWRAP = re.compile(r"white-space\s*:\s*nowrap")
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)
# A min-width that is not zero: a number, or var() / calc() / min() / max() / clamp().
MIN_WIDTH = re.compile(r"(^|[;\s{])min-width\s*:\s*(?!0(\.0*)?(px|%|r?em|vw)?\s*(;|!|$))(\d|\.\d|var\(|calc\(|min\(|max\(|clamp\()")
# overflow-x: auto / scroll, or the shorthand overflow with auto / scroll as its first (x) value.
OVERFLOW_X = re.compile(r"(^|[;\s{])(overflow-x\s*:\s*|overflow\s*:\s*)(auto|scroll)\b")
# A segment group: .seg, and GlyphGarage's Deg / Rad / Grad (.ca-ang). shortcut: other group classes are not known.
SEG_PRESSED = re.compile(r"\.(seg|ca-ang)(?![\w-])[^,]*?(?<!:not\()\[\s*aria-pressed\s*=\s*[\"']?true")
SOLID_ACCENT = re.compile(r"(^|[;\s{])background(-color)?\s*:\s*var\(\s*--accent\s*[,)]")
# components.md "Focus ring on the page note". A hidden page heading that takes the focus: an h1 in the markup with
# tabindex="-1" and a visually-hidden class (sr-only, visually-hidden), or an h1 that script finds and gives
# tabindex -1 on the same line (BootBay: $('[data-view="x"] h1'); if (h) { h.tabIndex = -1; ...).
# shortcut: a heading hidden by another class, or found on an earlier line than its tabindex, is not seen; a visible
# h1 with tabindex -1 (BootBay's search title) does not count.
H1_HIDDEN_CLASS = re.compile(r"""(^|\s)class\s*=\s*["'][^"']*\b(sr-only|visually-hidden)\b""")
H1_TABINDEX_ATTR = re.compile(r"""(^|\s)tabindex\s*=\s*["']?-1(?!\d)""")
H1_FOCUS_SCRIPT = re.compile(r"""[\s'"(\]]h1['")\]][^\n]{0,80}(\.tabIndex\s*=\s*-1(?!\d)|setAttribute\(\s*["']tabindex["']\s*,\s*["']?-1(?!\d))""")
# The ring rule: h1:focus-visible inside the selector, and the selector ends at the page note itself.
RING_SELECTOR = re.compile(r"h1:focus-visible.*\.page-note(?![\w-])[^\s>+~,]*$")
PAGE_NOTE = re.compile(r"\.page-note(?![\w-])")


def split_selectors(sel):
    """A selector list split at its top-level commas (a comma inside :has() or :is() does not split)."""
    out, depth, start = [], 0, 0
    for i, ch in enumerate(sel):
        depth += ch == "("
        depth -= ch == ")"
        if ch == "," and depth == 0:
            out.append(sel[start:i].strip())
            start = i + 1
    return out + [sel[start:].strip()]


def draws_ring(body):
    """True when the declarations draw a visible outline: the outline shorthand, or outline-style plus outline-width,
    with no none / hidden / transparent and no zero width."""
    decl = {k.strip().lower(): v.strip().lower() for k, v in (d.split(":", 1) for d in body.split(";") if ":" in d)}
    value = decl.get("outline") or " ".join(decl.get(k, "") for k in ("outline-style", "outline-width", "outline-color"))
    if not value.strip() or re.search(r"\b(none|hidden|transparent)\b", value):
        return False
    if "outline" not in decl and not decl.get("outline-style"):
        return False
    return not re.search(r"(^|\s)0(\.0*)?(px|em|rem)?(\s|$)", value)


def page_note_ring_missing(css, page):
    """components.md "Focus ring on the page note": a page with a hidden focusable h1 and a .page-note needs a
    top-level rule that gives the page note an outline while the h1 has :focus-visible."""
    markup = COMMENT.sub("", page)
    hidden_h1 = any(name.lower() == "h1" and H1_TABINDEX_ATTR.search(attrs) and H1_HIDDEN_CLASS.search(attrs)
                    for name, attrs in TAG.findall(markup)) or bool(H1_FOCUS_SCRIPT.search(markup))
    css = CSS_COMMENT.sub("", css)
    if not hidden_h1 or not any(PAGE_NOTE.search(sel) for sel, _ in CSS_RULE.findall(css)):
        return False
    return not any(RING_SELECTOR.search(s) and draws_ring(body)
                   for sel, body in top_rules(css) for s in split_selectors(sel))


# components.md "Score bars" (agreed 2026-12-12, PromptPrism Optimise). A page has score bars when a CSS rule styles a
# bar's fill as ".bar i" or ".bar > i". shortcut: a bar drawn another way (a ::before, a <meter>) is not seen.
BAR_FILL = re.compile(r"\.bar(?![\w-])[^\s>+~]*\s*>?\s*i(?![\w-])")
BAR_ONLY = re.compile(r"\.bar(?![\w-])[^\s>+~]*$")
STATUS_FILL = re.compile(r"(^|[;\s{])background(-color)?\s*:\s*var\(\s*--(perfect|good|marginal|tight)\s*[,)]")
BAR_BORDER = re.compile(r"(^|[;\s{])border\s*:[^;]*\bsolid\b", re.I)
HIGHLIGHT_FILL = re.compile(r"(^|[;\s{])background(-color)?\s*:\s*highlight\b", re.I)
CLASS_BAR = re.compile(r"""(^|\s)class\s*=\s*(["'])(?:[^"']*\s)?bar(?:\s[^"']*)?\2""")
ROLE_IMG = re.compile(r"""(^|\s)role\s*=\s*["']?img\b""", re.I)
ARIA_NAME = re.compile(r"""(^|\s)aria-label(ledby)?\s*=\s*["'][^"'\s]""", re.I)
BAR_FILL_CHILD = re.compile(r"\s*<i\b")


def score_bar_faults(css, page):
    """components.md "Score bars": (fills with a status colour, contrast-theme rules missing, bars without
    role="img" and a name). All zero / False for a page without score bars."""
    css = CSS_COMMENT.sub("", css)
    rules = [(s, body) for sel, body in CSS_RULE.findall(css) for s in split_selectors(sel)]
    if not any(BAR_FILL.search(s) for s, _ in rules):
        return 0, False, 0
    status = sum(1 for s, body in rules if BAR_FILL.search(s) and STATUS_FILL.search(body))
    forced = [(s, body) for b in dark_media_bodies(css, FORCED_MEDIA) for sel, body in top_rules(b) for s in split_selectors(sel)]
    forced_missing = not (any(BAR_ONLY.search(s) and BAR_BORDER.search(body) for s, body in forced)
                          and any(BAR_FILL.search(s) and HIGHLIGHT_FILL.search(body) for s, body in forced))
    # A score bar holds its fill (<i>) right inside; a .bar without one is something else, such as GlyphGarage's tool
    # bars next to PromptPrism's score bars in OmniKit's one page (2026-12-20).
    text = COMMENT.sub("", page)
    unnamed = sum(1 for m in TAG.finditer(text)
                  if CLASS_BAR.search(m.group(2)) and BAR_FILL_CHILD.match(text, m.end())
                  and not (ROLE_IMG.search(m.group(2)) and ARIA_NAME.search(m.group(2))))
    return status, forced_missing, unnamed


# components.md "Paste-back box" (agreed 2026-12-12, PromptPrism Online chat). A page has one when a tag (also in a
# script template string) has the class chat-wait. shortcut: only the box's own tag and the step rule are read; the
# label of its text box and the refusal line are checked by the app's own page test.
CLASS_CHAT_WAIT = re.compile(r"""(^|\s)class\s*=\s*(["'])(?:[^"']*\s)?chat-wait(?:\s[^"']*)?\2""")
ROLE_GROUP = re.compile(r"""(^|\s)role\s*=\s*["']?group\b""", re.I)
LABELLEDBY = re.compile(r"""(^|\s)aria-labelledby\s*=\s*["'][^"'\s]""", re.I)
CHAT_STEPS = re.compile(r"\.chat-steps(?![\w-])")


def paste_back_faults(css, page):
    """components.md "Paste-back box": (boxes without role="group" and aria-labelledby, contrast-theme border of the
    steps missing). (0, False) for a page without one."""
    boxes = [attrs for _, attrs in TAG.findall(COMMENT.sub("", page)) if CLASS_CHAT_WAIT.search(attrs)]
    if not boxes:
        return 0, False
    unnamed = sum(1 for a in boxes if not (ROLE_GROUP.search(a) and LABELLEDBY.search(a)))
    css = CSS_COMMENT.sub("", css)
    forced = [(s, body) for b in dark_media_bodies(css, FORCED_MEDIA) for sel, body in top_rules(b) for s in split_selectors(sel)]
    return unnamed, not any(CHAT_STEPS.search(s) and BAR_BORDER.search(body) for s, body in forced)


# components.md "Version tabs row" (agreed 2026-12-12, PromptPrism Refine), and every other row of tabs: a
# role="tablist" has a name (aria-label or aria-labelledby), so a screen reader says which tabs these are ("Versions",
# "About version 3"). shortcut: only the tablist's own tag is read, also in a script template string.
ROLE_TABLIST = re.compile(r"""(^|\s)role\s*=\s*["']?tablist\b""", re.I)


def unnamed_tablists(page):
    """components.md "Version tabs row": the number of role="tablist" tags without aria-label or aria-labelledby."""
    return sum(1 for _, attrs in TAG.findall(COMMENT.sub("", page)) if ROLE_TABLIST.search(attrs) and not ARIA_NAME.search(attrs))
# Start tags (a ">" inside a quoted value does not end one) and their attributes, outside HTML comments; tags inside
# script template strings count too, as apps build boxes that way (components.md, AI advice in tools).
COMMENT = re.compile(r"<!--.*?-->", re.S)
TAG = re.compile(r"""<([a-zA-Z][\w-]*)((?:[^<>"']|"[^"]*"|'[^']*')*)>""")
ATTR = re.compile(r"""(?<![\w:-])([a-zA-Z][\w:-]*)\s*=\s*("[^"]*"|'[^']*'|[^\s"'=<>`]+)""")


def live_busy_lines(text):
    """Start tags of a waiting line (class ai-busy) that is a live region: aria-live polite or assertive, a role
    status, alert or log, or an <output> element.
    shortcut: only the tag's own attributes; a live element around it, or one made live with setAttribute in script,
    is not seen. Upgrade to an HTML parser with a stack if an app ever does that."""
    found = []
    for name, rest in TAG.findall(COMMENT.sub("", text)):
        attrs = {k.lower(): v.strip("\"'") for k, v in ATTR.findall(rest)}
        if "ai-busy" not in attrs.get("class", "").split():
            continue
        roles = set(attrs.get("role", "").lower().split())
        if name.lower() == "output" or attrs.get("aria-live", "").strip().lower() in ("polite", "assertive") or roles & {"status", "alert", "log"}:
            found.append(name)
    return found


# components.md "Diagrams": a picture (an <svg role="img">) has a name for a screen reader (aria-label or
# aria-labelledby), and an SVG part takes its colour from a token through a class, never a hex colour in its own
# fill, stroke or stop-color attribute. Script template strings count too, as apps build pictures that way.
SVG_PART = {"svg", "g", "path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "text", "tspan", "stop", "use", "marker", "pattern"}
HEX_COLOUR = re.compile(r"^#[0-9a-fA-F]{3,8}$")


def diagram_faults(text):
    """(pictures without a name, SVG parts with a hex colour) in the page's tags.
    shortcut: only the tag's own attributes; a style="fill:#..." or a colour set from script is not seen."""
    unnamed, hexed = 0, 0
    for name, rest in TAG.findall(COMMENT.sub("", text)):
        tag = name.lower()
        if tag not in SVG_PART:
            continue
        attrs = {k.lower(): v.strip("\"'").strip() for k, v in ATTR.findall(rest)}
        if tag == "svg" and attrs.get("role", "").lower() == "img" and not (attrs.get("aria-label") or attrs.get("aria-labelledby")):
            unnamed += 1
        if any(HEX_COLOUR.match(attrs.get(a, "")) for a in ("fill", "stroke", "stop-color")):
            hexed += 1
    return unnamed, hexed


# components.md "Diagrams" (owner's choice A, 2026-12-05, GlyphGarage N16): an outline in a picture (a CSS rule for an
# svg.<class> picture) uses --field-line, never --line or --line-2: those are about 1.4:1, under WCAG 1.4.11's 3:1.
SVG_SELECTOR = re.compile(r"\bsvg\.[\w-]")
FAINT_STROKE = re.compile(r"(^|[;{\s])stroke\s*:\s*var\(\s*--line(-2)?\s*\)")


def faint_diagram_outlines(css):
    """How many CSS rules for a picture (selector with svg.<class>) set stroke to --line or --line-2."""
    return sum(1 for sel, body in CSS_RULE.findall(css) if SVG_SELECTOR.search(sel) and FAINT_STROKE.search(body))

# components.md "Two-level tabs …" (owner's choice, 2026-12-05, GlyphGarage GG 56): a jump bar is a nav named "On this
# tab" (one row of tabs) or "On this topic" (groups with topics), and its visible label says the same with a colon.
JUMP_NAV = re.compile(r"<nav\b([^>]*)>\s*<span\b[^>]*>([^<]*)</span>", re.I)
JUMP_LABEL = re.compile(r"""\baria-label\s*=\s*["'](On this [^"']*)["']""", re.I)
# A group row of two-level tabs (class nbg-grps in the markup) and the wrap rule it needs (GG 61).
GROUP_ROW = re.compile(r"""class\s*=\s*["'][^"']*\bnbg-grps\b""", re.I)
GROUP_WRAP = re.compile(r"flex-wrap\s*:\s*wrap\b", re.I)


def jump_label_faults(text):
    """How many jump bars (nav named "On this …") use another name than "On this tab" / "On this topic", or show a
    label that is not that name plus a colon. shortcut: only a label span right after the nav's start tag is read."""
    bad = 0
    for attrs, shown in JUMP_NAV.findall(COMMENT.sub("", text)):
        m = JUMP_LABEL.search(attrs)
        if m and (m.group(1) not in ("On this tab", "On this topic") or shown.strip() != m.group(1) + ":"):
            bad += 1
    return bad

# Sections 4 and 6 of SKILL.md: the rules a script can see in the text of a page.
BUILT = re.compile(r'"built"\s*:\s*"(\d{4}-\d{2}-\d{2})"')
BUILD_MARKERS = ("__BUILD_INFO__", "/*BUILD_JSON*/")
RELEASE = re.compile(r"v\d{4}\.\d{2}\.\d{2}(-\d+)?")
PAGE_RULES = [
    (re.compile(r'class="[^"]*\bbrand-sub\b'), 'no version line under the name (class "brand-sub"; section 4)'),
    (re.compile(r"dev build"), 'no "dev build" text: without a release version the page shows "dev build <commit>" (section 6)'),
    (re.compile(r"About and licences"), 'no "About and licences" item in the Tools menu (section 4)'),
    (re.compile(r"""<html\b[^>]*\bdata-theme=["']dark["']""", re.I),
     'the page does not open dark: <html> needs data-theme="dark" in the markup (section 4, owner 2026-12-08)'),
]
README_HEADING = re.compile(r"^#{1,6}[ \t]+.*(which version do i have|how to check your version)", re.I | re.M)


def in_git_repo(path):
    here = path.resolve().parent
    return any((p / ".git").exists() for p in (here, *here.parents))


def check_page(path, text):
    """Faults and notes of the version and top-bar rules in the raw text of an .html page."""
    faults = [msg for rx, msg in PAGE_RULES if not rx.search(text)]
    m = BUILT.search(text)
    if not m:
        if not any(k in text for k in BUILD_MARKERS):
            faults.append('no build-info object ("built", "commit", "version") and no build marker (section 6)')
        elif "dist" in (p.lower() for p in path.resolve().parent.parts):
            faults.append("built page in dist still has the build marker: the build did not fill the build-info (section 6)")
        return faults, []
    # "built" is the first key of every app's build-info; look only after it, so a "version" elsewhere in the page
    # (BootBay's ISO list) is never read as the build version
    near = text[m.start():m.end() + 400]
    c = re.search(r'"commit"\s*:\s*"([^"]*)"', near)
    v = re.search(r'"version"\s*:\s*"([^"]*)"', near)
    commit = c.group(1) if c else None
    version = v.group(1) if v else None
    if commit is None:
        faults.append('build-info has no "commit" (section 6)')
    elif commit == "local":
        if in_git_repo(path):
            faults.append('build-info commit is "local" in a git repo: the build must write git rev-parse --short=7 HEAD (section 6)')
    elif not re.fullmatch(r"[0-9a-f]{7,40}", commit):  # git gives more than 7 when 7 are not unique
        faults.append(f'build-info commit "{commit}" is not 7 characters of a git commit (section 6)')
    if version is None:
        faults.append('build-info has no "version" (section 6)')
    elif version and not RELEASE.fullmatch(version):
        faults.append(f'build-info version "{version}" is not vYYYY.MM.DD or vYYYY.MM.DD-N (section 6)')
    shown = version or f"dev build {commit}"
    return faults, [f"build-info: built {m.group(1)}, shows \"{shown}\""]


def check_readme(path):
    text = path.read_text(encoding="utf-8")
    faults = []
    if not README_HEADING.search(text):
        faults.append('no heading "Which version do I have?" or "How to check your version" (section 6)')
    if "dev build" not in text:
        faults.append('it does not explain "dev build" (section 6)')
    return faults


def check(path, ref):
    text = css_text(path)
    app = blocks(text)
    faults, notes = [], []
    page_text = ""  # the whole page (markup and script); text holds only its CSS
    if path.suffix.lower() in (".html", ".htm"):
        page_text = path.read_text(encoding="utf-8")
        faults, notes = check_page(path, page_text)
        # components.md "AI advice in tools": a waiting line with the seconds is not a live region, or a screen reader
        # reads it every second. A warning, not a fault (new 2026-12-04, observe mode as below).
        busy = live_busy_lines(page_text)
        if busy:
            notes.append(f"WARNING: a waiting line (.ai-busy) is a live region ({len(busy)}x): drop aria-live / role and let the page's announcer say the start and the end once (components.md, AI advice in tools)")
        # components.md "Diagrams" (new 2026-12-05, GlyphGarage Network basics): a warning first, as above.
        unnamed, hexed = diagram_faults(page_text)
        if unnamed:
            notes.append(f"WARNING: a picture (svg role=\"img\") without aria-label or aria-labelledby ({unnamed}x): a screen reader cannot name it (components.md, Diagrams)")
        if hexed:
            notes.append(f"WARNING: an SVG part with a hex colour in fill, stroke or stop-color ({hexed}x): take the colour from a token through a class, so dark and forced colours work (components.md, Diagrams)")
        # components.md "Two-level tabs …" (new 2026-12-05, GG 56): a warning first (ship-check rule 5).
        jumps = jump_label_faults(page_text)
        if jumps:
            notes.append(f"WARNING: a jump bar label ({jumps}x) that is not \"On this tab:\" (one row of tabs) or \"On this topic:\" (groups with topics), or whose visible label differs from its aria-label (components.md, Two-level tabs)")
        # components.md "A group row that does not fit" (new 2026-12-06, GlyphGarage GG 61): a group row wraps, never
        # scrolls sideways. A warning first (ship-check rule 5).
        if GROUP_ROW.search(COMMENT.sub("", page_text)) and not any(
                re.search(r"\.nbg-grps\b", sel) and GROUP_WRAP.search(body) for sel, body in CSS_RULE.findall(text)):
            notes.append("WARNING: a group row (.nbg-grps) without a CSS rule .nbg-grps { flex-wrap: wrap }: a row that does not fit must wrap to a second line, not scroll sideways (components.md, Two-level tabs)")
    faint = faint_diagram_outlines(text)
    if faint:
        # A warning first (ship-check rule 5), like the other Diagrams checks.
        notes.append(f"WARNING: a picture outline (svg.<class> rule) with stroke --line or --line-2 ({faint}x): about 1.4:1, under 3:1; use --field-line (components.md, Diagrams)")
    if not HIDDEN_RULE.search(text):
        # A warning, not a fault: apps made before 2026-11-15 (TensorTailor) hide element by element.
        notes.append("WARNING: no general rule [hidden] { display: none !important; } (house-style.css base rules)")
    # components.md "Commands": the code of a command line (.cmd code) wraps, so a long path never scrolls the page.
    # A warning, not a fault (new 2026-12-04; ship-check rule 5: a new check warns first, blocks later with the OK).
    cmd_rules = [body for sel, body in CSS_RULE.findall(text) if CMD_CODE.search(sel)]
    if cmd_rules and (not any(WRAPS.search(body) for body in cmd_rules) or any(NOWRAP.search(body) for body in cmd_rules)):
        notes.append("WARNING: a .cmd code rule without overflow-wrap: anywhere, or with white-space: nowrap: a long command scrolls the page (components.md, Commands)")
    # components.md "Page and card" › "Narrow window and zoom" (new 2026-12-05, PromptPrism V4-1): a body with a
    # min-width needs html { overflow-x: auto }, or below that width the page is cut off with no scrollbar. A warning
    # first (ship-check rule 5). Only top-level rules count (one inside @media applies only sometimes). shortcut: only
    # plain "body" and "html" / ":root" selectors are read.
    split = lambda pairs: [([s.strip() for s in CSS_COMMENT.sub("", sel).split(",")], body) for sel, body in pairs]
    top = split(top_rules(CSS_COMMENT.sub("", text)))
    if any("body" in sels and MIN_WIDTH.search(body) for sels, body in top) and not any(("html" in sels or ":root" in sels) and OVERFLOW_X.search(body) for sels, body in top):
        notes.append("WARNING: body has a min-width but html has no overflow-x: auto: below that width the page is cut off with no scrollbar (components.md, Page and card, Narrow window and zoom)")
    # components.md "Toolbar" › "Segment buttons" (new 2026-12-05, PromptPrism VG-2, the user's choice C): a pressed
    # segment button has the soft accent, never a solid --accent fill. A warning first (ship-check rule 5).
    solid = sum(1 for sels, body in split(CSS_RULE.findall(text)) if any(SEG_PRESSED.search(s) for s in sels) and SOLID_ACCENT.search(body))
    if solid:
        notes.append(f"WARNING: a pressed segment button (.seg or .ca-ang [aria-pressed=true]) with a solid --accent fill ({solid}x): use --accent-soft, --accent text and an inset --accent-ring (components.md, Toolbar, Segment buttons)")
    # components.md "No visible page heading" › "Focus ring on the page note" (new 2026-12-11, LensLoom 29, the user's
    # choice B): a hidden h1 that takes the focus cannot show a ring, so the page note does while it has the focus.
    # A warning first (ship-check rule 5).
    if page_note_ring_missing(text, page_text):
        notes.append("WARNING: a hidden page heading takes the focus, but no rule gives the page note a focus ring while it has it: add .view:has(> h1:focus-visible) > .page-note { outline: 2px solid var(--accent); outline-offset: 2px } (components.md, No visible page heading, Focus ring on the page note)")
    # components.md "Score bars" (new 2026-12-12, PromptPrism Optimise, the user's choice A): the fill is --accent,
    # never a status colour; a contrast theme gives the bar a border and its fill Highlight; each bar is a named
    # picture. A warning first (ship-check rule 5).
    bar_status, bar_forced, bar_unnamed = score_bar_faults(text, page_text)
    if bar_status:
        notes.append(f"WARNING: a score bar fill (.bar i) with a status colour ({bar_status}x): the fill is always --accent; a low score is no fault of the app (components.md, Score bars)")
    if bar_forced:
        notes.append("WARNING: score bars (.bar i) without their contrast-theme rules: in @media (forced-colors: active) give .bar border: 1px solid CanvasText and its fill background: Highlight (components.md, Score bars)")
    if bar_unnamed:
        notes.append(f"WARNING: a score bar (class=\"bar\") without role=\"img\" and an aria-label ({bar_unnamed}x): its number must never be told by length alone (components.md, Score bars)")
    # components.md "Paste-back box" (new 2026-12-12, PromptPrism Online chat, the user's choice B): the box is a named
    # group and its step boxes get a border in a contrast theme. A warning first (ship-check rule 5).
    chat_unnamed, chat_forced = paste_back_faults(text, page_text)
    if chat_unnamed:
        notes.append(f"WARNING: a paste-back box (class=\"chat-wait\") without role=\"group\" and aria-labelledby ({chat_unnamed}x): name it by its heading (components.md, Paste-back box)")
    if chat_forced:
        notes.append("WARNING: a paste-back box without its contrast-theme rule: in @media (forced-colors: active) give the step boxes (.chat-steps > li) border: 1px solid CanvasText (components.md, Paste-back box)")
    # components.md "Version tabs row" (new 2026-12-12, PromptPrism Refine): every row of tabs has a name. A warning
    # first (ship-check rule 5).
    tablists = unnamed_tablists(page_text)
    if tablists:
        notes.append(f"WARNING: a row of tabs (role=\"tablist\") without aria-label or aria-labelledby ({tablists}x): a screen reader cannot say which tabs these are (components.md, Version tabs row)")
    # house-style.css "Windows contrast themes": an app that has taken over the shared contrast block carries it
    # unchanged (its own parts go in its own block). A warning, not a fault (new 2026-12-04, observe mode as above).
    # "Taken over" = at least half of the shared rules are there: an app with only its own forced-colors rules
    # (GlyphGarage) or none at all (TensorTailor, LensLoom) is not warned yet; they take the block over in their own
    # chats. shortcut: an own rule that undoes a shared one is not seen; check it by hand in a contrast theme.
    ref_forced = forced_rules(css_text(REFERENCE))
    missing = ref_forced - forced_rules(text)
    if missing and len(missing) * 2 <= len(ref_forced):
        names = ["; ".join(s.strip() for s in re.findall(r"[^,{]+", m.split("{")[0])[:3]) for m in sorted(missing)]
        notes.append(f"WARNING: the contrast block (forced-colors) differs from house-style.css in {len(missing)} shared rule(s): " + " | ".join(n[:70] for n in names))
    shared = 0
    for name, ref_tokens in ref.items():
        for key, value in ref_tokens.items():
            shared += 1
            got = app[name].get(key)
            if got is None:
                faults.append(f"{name}: {key} is missing (house style: {value})")
            elif got != value:
                faults.append(f"{name}: {key} is {got}, house style says {value}")
    for name in BLOCKS:
        for key in ACCENT_TOKENS:
            if key not in app[name]:
                faults.append(f"{name}: accent token {key} is missing")
    for key in ACCENT_TOKENS:
        if key in app["dark"] and key in app["chosen"] and app["dark"][key] != app["chosen"][key]:
            faults.append(f"{key} differs between the two dark blocks")
    themes = [("light", app["light"], False), ("dark", {**app["light"], **app["chosen"]}, False)]
    for set_name, set_blocks in sorted(accent_sets(text).items()):
        for name in BLOCKS:
            for key in ACCENT_TOKENS:
                if key not in set_blocks.get(name, {}):
                    faults.append(f"accent set {set_name}, {name}: accent token {key} is missing")
        for key in ACCENT_TOKENS:
            d, c = set_blocks.get("dark", {}).get(key), set_blocks.get("chosen", {}).get(key)
            if d is not None and c is not None and d != c:
                faults.append(f"accent set {set_name}: {key} differs between the two dark blocks")
        light_set = {**app["light"], **set_blocks.get("light", {})}
        themes += [(f"accent set {set_name}, light", light_set, True),
                   (f"accent set {set_name}, dark", {**light_set, **app["chosen"], **set_blocks.get("chosen", {})}, True)]
    for theme, tokens, only_accent in themes:
        panel = parse_colour(tokens.get("--panel", ""))
        bg = parse_colour(tokens.get("--bg", ""))
        accent = parse_colour(tokens.get("--accent", ""), panel or (1, 1, 1))
        text = parse_colour(tokens.get("--accent-text", ""), accent or (1, 1, 1))
        pairs = [("--accent on --panel", accent, panel), ("--accent on --bg", accent, bg),
                 ("--accent-text on --accent", text, accent)]
        for label, fg, bgc in pairs:
            if fg is None or bgc is None:
                faults.append(f"{theme}: cannot read the colours for {label}")
                continue
            ratio = contrast(fg, bgc)
            (faults if ratio < 4.5 else notes).append(f"{theme}: {label} = {ratio:.2f}:1" + (" (below 4.5)" if ratio < 4.5 else ""))
        # Accent text on an accent-soft fill (the current side-bar item, a hovered button, a chosen chip): the soft
        # fill is see-through, so it is laid over each surface it sits on (agreed 2026-12-04, BootBay GUI review:
        # BootBay's light lime came to 4.12:1 here while every other app passed).
        soft_raw = tokens.get("--accent-soft", "")
        for under in ("--side", "--panel", "--panel-2"):
            base = parse_colour(tokens.get(under, ""))
            if base is None and under == "--side":
                continue  # an app without a side bar
            soft = parse_colour(soft_raw, base) if base else None
            fg = parse_colour(tokens.get("--accent", ""), soft or (1, 1, 1))
            if fg is None or soft is None:
                faults.append(f"{theme}: cannot read the colours for --accent on --accent-soft over {under}")
                continue
            ratio = contrast(fg, soft)
            (faults if ratio < 4.5 else notes).append(f"{theme}: --accent on --accent-soft over {under} = {ratio:.2f}:1" + (" (below 4.5)" if ratio < 4.5 else ""))
        if only_accent:
            continue  # an accent set changes only the accent: the status and field lines are the main ones
        # A status tag (.tag.ok / .info / .warn / .bad: --perfect, --good, --marginal, --tight on its own -soft fill)
        # sits on a card (--panel-2), a panel or the page; the see-through fill is laid over each (agreed 2026-12-05,
        # BootBay review: the old light green #0f7a3c and amber #a65306 came to 4.40:1 and 4.39:1 over --bg).
        for status in ("--perfect", "--good", "--marginal", "--tight"):
            for under in ("--panel", "--panel-2", "--bg"):
                base = parse_colour(tokens.get(under, ""))
                soft = parse_colour(tokens.get(status + "-soft", ""), base) if base else None
                fg = parse_colour(tokens.get(status, ""), soft or (1, 1, 1))
                if fg is None or soft is None:
                    faults.append(f"{theme}: cannot read the colours for {status} on {status}-soft over {under}")
                    continue
                ratio = contrast(fg, soft)
                (faults if ratio < 4.5 else notes).append(f"{theme}: {status} on {status}-soft over {under} = {ratio:.2f}:1" + (" (below 4.5)" if ratio < 4.5 else ""))
        # The border of an input field must stand out from the field and from what is around it: 3:1 (WCAG 1.4.11).
        field = parse_colour(tokens.get("--field-line", ""), panel or (1, 1, 1))
        for under in ("--panel", "--panel-2", "--raised", "--sunken", "--bg"):  # every surface a field sits on
            bgc = parse_colour(tokens.get(under, ""))
            if field is None or bgc is None:
                faults.append(f"{theme}: cannot read the colours for --field-line on {under}")
                continue
            ratio = contrast(field, bgc)
            (faults if ratio < 3 else notes).append(f"{theme}: --field-line on {under} = {ratio:.2f}:1" + (" (below 3)" if ratio < 3 else ""))
    return shared, faults, notes


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        ref = blocks(css_text(REFERENCE))
    except (OSError, UnicodeDecodeError) as e:
        print(f"cannot read the house style {REFERENCE}: {e}")
        return 2
    worst = 0
    args = argv[1:]
    readmes = []
    while "--readme" in args:
        i = args.index("--readme")
        if i + 1 >= len(args):
            print("--readme needs a file")
            return 2
        readmes.append(Path(args[i + 1]))
        del args[i:i + 2]
    for path in readmes:
        try:
            faults = check_readme(path)
        except (OSError, UnicodeDecodeError) as e:
            print(f"{path}: cannot read it: {e}")
            worst = 2
            continue
        if faults:
            print(f"FAULT {path}: {len(faults)} problem(s)")
            for f in faults:
                print(f"  - {f}")
            worst = max(worst, 1)
        else:
            print(f"OK {path}: explains which version you have")
    for arg in args:
        path = Path(arg)
        try:
            shared, faults, notes = check(path, ref)
        except (OSError, UnicodeDecodeError) as e:
            print(f"{path}: cannot read it: {e}")
            worst = 2
            continue
        if faults:
            print(f"FAULT {path}: {len(faults)} problem(s)")
            for f in faults:
                print(f"  - {f}")
            worst = max(worst, 1)
        else:
            print(f"OK {path}: {shared} shared tokens match the house style")
        for n in notes:
            print(f"  {n}" if n.startswith(("WARNING", "build-info")) else f"  contrast {n}")
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv))
