# Apps in the suite and their accent colours

Each app has its own accent, so the user sees at once which app is open. Everything else is shared
(`house-style.css`). Add a new app here before you build it; `scripts/check_house_style.py` checks the contrast.

| App | Folder | GitHub repo | Theme key | Accent | Logo icon |
|---|---|---|---|---|---|
| TensorTailor | `D:\AI\tools\llmfit-studio` | jan-stegeman/tensortailor | `tt-theme` | indigo | "T" line icon |
| GlyphGarage | `D:\AI\tools\glyph-garage` | jan-stegeman/glyphgarage (private) | `gg-theme` | teal | "G" with a spark |
| PromptPrism | `D:\AI\tools\prompt-prism` | jan-stegeman/promptprism (planned, private) | `pp-theme` | fuchsia | prism: triangle, one ray in, two out |
| LensLoom | `D:\AI\tools\lens-loom` | jan-stegeman/lensloom (private) | `ll-theme` | violet | lens aperture (Lucide "aperture", ISC) |
| BootBay | `D:\AI\tools\bootbay` | jan-stegeman/bootbay (private) | `bb-theme` | lime | USB stick |
| OmniKit | `D:\AI\tools\omnikit` | jan-stegeman/omnikit (planned, private) | engine setting `look` | lime (same as BootBay) | USB stick |

## Accent tokens

Put them in the same three blocks as the shared tokens: `:root`, the dark `@media` block and
`:root[data-theme="dark"]`. The `--logo-*` tokens can stay in `:root` only (the logo looks the same in both themes).

### TensorTailor: indigo (the reference; its .logo has the gradient written in)

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#4f46e5` | `#8a8cff` |
| `--accent-2` | `#4338ca` | `#6d6ff5` |
| `--accent-soft` | `rgba(79, 70, 229, .09)` | `rgba(138, 140, 255, .13)` |
| `--accent-text` | `#ffffff` | `#0b0d14` |
| `--accent-ring` | `rgba(79, 70, 229, .3)` | `rgba(138, 140, 255, .35)` |
| logo 1 / 2 / 3 / glow | `#a8aaff` / `#6d6ff5` / `#3b2fc9` / `rgba(109, 111, 245, .42)` | same |

### GlyphGarage: teal

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#0f766e` | `#2dd4bf` |
| `--accent-2` | `#115e59` | `#14b8a6` |
| `--accent-soft` | `rgba(15, 118, 110, .09)` | `rgba(45, 212, 191, .12)` |
| `--accent-text` | `#ffffff` | `#04201d` |
| `--accent-ring` | `rgba(15, 118, 110, .3)` | `rgba(45, 212, 191, .35)` |
| logo 1 / 2 / 3 / glow | `#8af0e2` / `#14b8a6` / `#0f5f58` / `rgba(20, 184, 166, .42)` | same |

Note: teal is close to the green status colour (`--perfect`), so GlyphGarage's "Offline" badge is neutral grey.

### PromptPrism: fuchsia (chosen by the user 2026-11-18 from fuchsia, pink and purple)

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#a21caf` | `#e879f9` |
| `--accent-2` | `#86198f` | `#d946ef` |
| `--accent-soft` | `rgba(162, 28, 175, .09)` | `rgba(232, 121, 249, .13)` |
| `--accent-text` | `#ffffff` | `#1a0520` |
| `--accent-ring` | `rgba(162, 28, 175, .3)` | `rgba(232, 121, 249, .35)` |
| logo 1 / 2 / 3 / glow | `#f5b4ff` / `#d946ef` / `#86198f` / `rgba(217, 70, 239, .42)` | same |

Contrast measured in headless Chrome: accent on panel 6.3:1 light / 7.4:1 dark, on bg 5.8:1 / 8.0:1, button text
6.3:1 / 7.9:1.

### LensLoom: violet (chosen by the user 2026-11-28 from violet, lime/olive and graphite)

LensLoom is the first app with a local server (Python on 127.0.0.1, keeps the Flux model loaded); its page talks only
to that server. Preview: `D:\AI\tools\lens-loom\design\accent-preview.html`.

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#6d28d9` | `#a78bfa` |
| `--accent-2` | `#5b21b6` | `#8b5cf6` |
| `--accent-soft` | `rgba(109, 40, 217, .09)` | `rgba(167, 139, 250, .13)` |
| `--accent-text` | `#ffffff` | `#120a24` |
| `--accent-ring` | `rgba(109, 40, 217, .3)` | `rgba(167, 139, 250, .35)` |
| logo 1 / 2 / 3 / glow | `#c4b5fd` / `#8b5cf6` / `#4c1d95` / `rgba(139, 92, 246, .42)` | same |

Contrast measured in headless Chrome: accent on panel 7.1:1 light / 6.7:1 dark, on bg 6.6:1 / 7.2:1, button text
7.1:1 / 7.0:1.

### BootBay: lime (the start page of the Ventoy disk; the same lime as its boot menu below)

BootBay's start page (`stick\Start.html`, built from `src\start.template.html` by `build-start.ps1`) is a suite app;
its build-info version comes from `BB_VERSION`. Its boot menu (below) is not an HTML page.

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#436b0d` | `#a3e635` |
| `--accent-2` | `#3f6212` | `#bef264` |
| `--accent-soft` | `rgba(67, 107, 13, .1)` | `rgba(163, 230, 53, .12)` |
| `--accent-text` | `#ffffff` | `#1a2e05` |
| `--accent-ring` | `rgba(67, 107, 13, .35)` | `rgba(163, 230, 53, .4)` |
| logo 1 / 2 / 3 / glow | `#d9f99d` / `#84cc16` / `#3f6212` / `rgba(132, 204, 22, .35)` (dark `.3`) | same |

OmniKit (the 2 TB stick rebuilt as one program, from 2026-12-16) uses the same lime tokens on purpose: it replaces
BootBay, and the boot menu is lime too, so the whole stick keeps one colour (the user chose lime 2026-12-17 after
seeing lime, graphite and bronze). Its theme is kept in the engine's settings, not in localStorage.
Since 2026-12-30 OmniKit's Settings has a **Colour** choice (components.md "Colour choice"): lime stays the default;
indigo (light `#4f46e5` / dark `#8a8cff`), teal (`#0d6b64` / `#2dd4bf`; the light one darker than GlyphGarage's so
the soft fill passes), fuchsia (`#a21caf` / `#e879f9`) and graphite (`#374151` / `#d1d5db`) are the others. Separate
apps still keep one accent each; violet stays LensLoom's (a separate program).

Light accent darker since 2026-12-04 (was `#4d7c0f`): on its own `--accent-soft` fill it came to 4.12-4.39:1 (side
bar, hovered buttons), below 4.5. `#436b0d` gives about 5.1-5.4:1 there and keeps `--accent-2` a different, darker
green. Contrast (check_house_style.py): accent on panel 6.27:1 light / 12.13:1 dark, button text 6.27:1 / 9.69:1.

## Reserved colours (not HTML apps)

These are not suite apps: they have no `web\` page, no light set and no house-style check. They are listed only so
that a new app does not take their colour.

### Ventoy boot menu: lime (GRUB2 theme "AI-Toolkit" on the 2 TB Ventoy disk, 2026-12-01; dark only)

The theme uses the dark house tokens (`--bg`, `--panel`, `--text`, `--faint`, amber `--marginal` for warnings).
Colours live in `D:\AI\tools\Ventoy2TB\theme\AI-Toolkit\theme_*.txt`, `theme\ventoy.json` (tip colour) and
`design\theme-mockup.html` (background, icons, selection); `tools\render_design.ps1` and `tools\build_theme.py` make
the PNGs. Change all of them together.

| Token | Dark |
|---|---|
| `--accent` | `#a3e635` |
| `--accent-2` | `#84cc16` |
| `--accent-soft` | `rgba(163, 230, 53, .13)` |
| logo 1 / 2 / 3 | `#d9f99d` / `#84cc16` / `#3f6212` |

Contrast (computed): accent on panel 12.1:1, on bg 13.1:1. Lime lies between green `--perfect` and amber
`--marginal`; the boot screen shows no green status and its warnings are amber text in a fixed place, so they stay
apart there. Lime is taken by BootBay and its successor OmniKit (above); any other new HTML app should not take it.

## Picking a colour for a new app

- Not used by another app above, and clearly different from the status colours: green `--perfect` (good),
  blue `--good` (info), amber `--marginal` (warning), red `--tight` (fault). Those keep their meaning in every app.
- Free examples: rose (light `#be123c`, dark `#fb7185`), pink (light `#be185d`, dark `#f472b6`). Rose and pink are
  near red: only for an app without fault messages. Purple (`#7e22ce` / `#c084fc`) is close to TensorTailor's indigo.
- Contrast (WCAG AA, 4.5:1 or more), checked by the script: `--accent` on `--panel` and on `--bg`, and
  `--accent-text` on `--accent`, in light and in dark.
- Show the user 2-3 accent choices as pictures (light and dark) and let them choose.
