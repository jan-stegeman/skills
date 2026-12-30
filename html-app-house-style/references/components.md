# Components: the shared look of tool pages (skill html-app-house-style, rule 3)

Agreed with the user on 2026-11-15 (GlyphGarage design pass, mockup B: "the finesse within the house style").
Reference: GlyphGarage `web/app.html` (Alt codes and ASCII table). Use these in every app; values are for
14px body text.

## Page and card
- Content area: padding `24px 28px 48px`; store the top padding in `--content-pad-top` (sticky headers use it).
- Card: `--panel`, `--radius`, `--elev`, padding `22px 26px 26px`, `max-width: 1480px` (no empty band on wide
  screens, no endless lines). Title `h1` 22px weight 650 (`--display`), one `--muted` sub line of 14px.
- Scrollbars: the thin `::-webkit-scrollbar` block of `house-style.css` (8px, a `--line-2` thumb, `--faint` on hover,
  no track and no arrows), in lists, tables, dialogs and Help alike. Never set `scrollbar-width` or `scrollbar-color`
  on an element: Chrome 121+ then shows its own bar there and ignores the block (agreed 2026-11-21).
- Narrow window and zoom (agreed 2026-12-05, PromptPrism full check V4-1; WCAG 1.4.10): a page whose `body` has a
  `min-width` (960px) never cuts anything off below it. Add `html { overflow-x: auto; overflow-y: hidden; }`: under
  960 CSS px (a 1280 px window at 150% zoom is 853 CSS px) the page then gets a horizontal scrollbar, so Help and the
  ☰ Tools menu at the right end of the top bar stay in reach. Without it, `body { overflow: hidden }` passes to the
  window and cuts them off with no scrollbar. `html, body { height: 100% }` keeps the body inside the window above that
  scrollbar; the scroll areas inside keep their own scrolling. A full reflow at 320 px is not a goal for these desktop
  tools (rule 12 of user-preferences: PC only). Test: an 800 × 600 window, the page scrolls sideways and the ☰ button
  can be scrolled into view. `check_house_style.py` warns when `body` has a `min-width` and `html` has no
  `overflow-x: auto`. PromptPrism has it first; TensorTailor, GlyphGarage, LensLoom and BootBay follow in their own
  chats.

## Steps ("how to")
- Equal boxes in one row: `display: grid; grid-template-columns: repeat(N, minmax(0, 1fr)); gap: 16px` (16 px since
  2026-12-06, the same gap as the page grid; BootBay redesign, the user's OK).
- Each box `--panel-2` + `--elev`, radius 10px, padding `10px 12px 10px 42px`; the number in a 20px accent circle,
  `position: absolute; left: 12px; top: 10px`. Never a wrapping flex row (uneven steps look homemade).
- A sub line under the step name gets at most 2 lines (`-webkit-line-clamp: 2`, `text-wrap: balance`, no single word
  alone) and the whole text as its `title`.
- Four steps in a narrow window: below 1200 px the row becomes 2 × 2 (`repeat(2, minmax(0, 1fr))`), so a step title
  never needs three lines (agreed 2026-12-04, BootBay GUI review).

## Toolbar
- View switch = real tabs (`role="tablist"`, arrow keys, Home/End, only the chosen tab has `tabindex="0"`),
  buttons 32px high. Filter box 36px high, at most 460px wide. Group chips 30px high, 12.5px text.
- The chosen tab is `--panel` on a `--panel-2` track. In dark mode `--panel` is darker than the track (1.06:1), so
  there, in both dark paths, it is `color-mix(in srgb, var(--text) 9%, var(--panel-2))` (1.27:1). PromptPrism `.tabs`
  and GlyphGarage `.seg` (2026-11-21).
- Segment buttons (a short group of `aria-pressed` buttons, such as Before / Split / After, Smooth / Pixel art or a
  scale; agreed 2026-12-05, PromptPrism full check VG-2, the user chose "C: soft accent" after a picture of three
  styles): the pressed button has the soft accent, as a pressed toggle such as Fit: `--accent-soft` fill, `--accent`
  text, a 1px inset `--accent-ring`. Never a solid `--accent` fill: in a picture editor three or four groups then show
  filled blocks that compete with the one filled main button (Apply). Contrast: `--accent` on `--accent-soft` is checked
  by `check_house_style.py` (5.48:1 light, 6.10:1 dark in PromptPrism). The shared contrast block keeps the pressed
  button visible in forced colours (`[aria-pressed="true"]`). Tabs (`role="tablist"`) keep the calm style above.
  `check_house_style.py` warns for a `.seg … [aria-pressed="true"]` or `.ca-ang … [aria-pressed="true"]` rule with
  `background: var(--accent)`. PromptPrism has it first; LensLoom (solid today), GlyphGarage (the calculator's
  Deg / Rad / Grad, `.ca-ang`, solid today) and TensorTailor (calm lift today) follow in their own chats.
- Input fields, lists (`select`), number boxes and search boxes: a 1px `--field-line` border on a `--sunken` fill;
  on focus the border is `--accent`. `--field-line` stands out 3:1 or more from `--panel`, `--panel-2`, `--raised`, `--sunken`
  and `--bg` (3.4:1 light, 3.3:1 dark; WCAG 1.4.11 asks 3:1 for the edge that shows where a control is), and
  `check_house_style.py` checks it. Never `--line` or `--line-2` for a field's edge: 1.3:1 is too faint (owner's
  choice B, 2026-11-23; this replaces the dark-only `--line-2` border of the search box).
- Controls that belong to some views only get `data-views="a b"` and are hidden in the other views.
- Many tabs in a narrow column (PromptPrism's result): short names on the buttons where needed; such a tab gets the
  full name as `title` and an `aria-label` that holds the visible name too (for example "JSON: Raw answer", plus
  ", 3 missing"). A row that still does not fit scrolls sideways instead of wrapping (`flex-wrap: nowrap;
  overflow-x: auto`, buttons `flex: none`, focus ring inside the button with `outline-offset: -2px`); the render
  code saves and restores `scrollLeft` when it draws the row again and scrolls the chosen tab into view.
- A tab with a count ("History 1"; agreed 2026-12-21, OmniKit's Prompts room, where PromptPrism had the number in its
  side menu): the number follows the name inside the tab button, in a `<span>` with `--muted` colour, weight 400 and
  `font-variant-numeric: tabular-nums`; the span is empty and hidden (`:empty { display: none }`) at 0. The name stays
  the tab's label; the number changes only when the list changes, never a badge or a filled pill.

## Tiles (cheat-sheet view)
- Grid `repeat(auto-fill, minmax(86px, 1fr))`, gap 8px; tile 94px high, `--panel-2` + `--elev`, radius 10px.
- Big glyph 27px; the main code 600 12px `--mono` in `--accent`; the second code 11px `--mono` `--muted`;
  missing code = a `--faint` dash. Hover: `--accent-soft` + inset ring `--accent-ring`.
- A tile is a `<button>`: `aria-label` = character, name and every code; `title` = the name. Groups get an `h2`
  with a live count (the number of tiles that match the filter); a group without matches is hidden.
- Always offer a table view of the same data (names, for search and screen readers); one filter drives both.
- Word tiles (word lists, for example BIP39): grid `minmax(118px, 1fr)`, tile 62px high; the word 15px `--muted`
  with the part that matters (the first 4 letters) 650 `--text`; the number below like the main code. Their filter
  matches from the start of a word, and a typed number is that exact item number (`data-match="start"`).

## Tables
- Header: `position: sticky; top: calc(-1 * var(--content-pad-top))`, `--panel` background, inset bottom line,
  11px uppercase, letter-spacing .05em, `white-space: nowrap` (one fixed height). Cells padding `7px 12px`.
- The scrolling content area gets `scroll-padding-top` a bit more than the header height (48px): a control that
  gets keyboard focus then scrolls below the header, never behind it. Test it: focus a Copy button that sits under
  the header and check that `elementFromPoint` on its centre returns the button.
- Row actions (Copy): `opacity: 0`, shown on row hover and on `:focus-visible` (keyboard users see them).
- Equal row heights: a big glyph cell gets `line-height: 1`; cells with a glyph or a button get no vertical
  padding, so plain text sets the row height. Test it (row heights within 2px).

## Charts and grids of codes
- Each chart is its own panel: `--panel-2` + `--elev`, radius 12px, padding `14px 16px 16px`; `h2` 14px plus a
  `--muted` 12.5px sub line. Table `border-spacing: 4px`.
- Cells: `--panel` + `--elev`, radius 8px, 54px high; glyph `400 19px/1 var(--mono)` (box-drawing characters join
  up), code 10.5px `--mono` `--muted`; empty cell transparent with an inset `--line` ring.
- Invisible characters (space, nbsp, soft hyphen, empty) show a tag: `600 9px`, uppercase, letter-spacing .06em,
  `--sunken` background, `--muted` text.

## Menu and tips
- Menu glyphs: 26px tiles, radius 7px, `--panel-2` + `--elev`, `600 11.5px var(--mono)`; the open tool's tile is
  `--accent` with `--accent-text`.
- Group colours with line icons (GlyphGarage only, app-only tokens, the user's choice "B rustig" 2026-11-27; a sister
  app may take it over, ask the user first): every tool a Lucide line icon (ISC; 15px, stroke 2) in its 26px tile, one
  ink + soft tile per menu group (`--gN-ink` / `--gN-tile` in all three token blocks; light ink on a ~50 tile, dark
  ink on the 500 hue at ~18%), a 1px inset hairline of the ink at 14%; never a status colour; the open tool keeps the
  solid `--accent` tile. One function draws the tile for the menu, search results, Help rows and "Related tools"
  chips; Help shows the buttons' own icons neutral grey (`--panel-2`, `--text-2`), never in a group colour. Test: an
  own icon per tool, one colour per group, icon on tile at least 4.5:1 in light and dark. Reference: GlyphGarage
  `TOOL_IC`, `toolGl()` and `tools/test-group-colours.json`.
- Tips ("Good to know"): `--panel-2` + `--elev`, radius 10px, padding `14px 18px`, a 3px `--accent` left edge.
- Toast and the screen-reader line inside dialogs (2026-11-23, PromptPrism): a modal `dialog` (`showModal()`) lies
  in the top layer, covers everything else and makes the rest of the page inert, so a `#toast` or `aria-live` line
  outside it is hidden under it and not read aloud. Move both into the dialog opened last (a MutationObserver on the
  `open` attribute of every dialog, a stack of open ones; back to `body` when none is open), before any text is set.
  In a dialog with a button bar (`.dlg-foot`) the toast sits 12px above that bar (`position: absolute`), never over
  its buttons. A fallback `<textarea>` for Copy goes into the same dialog. Test it: `document.elementFromPoint` at
  the toast's centre is the toast while a dialog is open. (GlyphGarage and TensorTailor still had the toast outside
  their dialogs on 2026-11-23: each app's own chat fixes it.)
- Toast time (2026-12-02, PromptPrism, the owner's choice): about 60 ms a character, at least 2.2 s
  (`Math.max(2200, 60 * text.length)`); a failure message ("Not saved…", "Could not…") stays until the next click or
  key; TensorTailor 3.2 s and GlyphGarage 1.8 s fixed times move to this rule in their own chats.

## Side menu: stars, a Pinned group and one open group (agreed 2026-12-29, OmniKit; the user chose "A" on a page with three labelled designs `D:\AI\OmniKit\review-2026-12-29\menu-choice.html`)
- For a side menu with many rooms in groups that no longer fits one screen (OmniKit: 26 rooms in 4 groups at
  1600 x 1000). Group heads keep their fold arrow (`.nav-head`, 13px chevron, `rotate(-90deg)` when folded).
- A star at the end of every room row: its own `button.nav-star` beside the room link (never inside it), 24px square,
  radius 6px, a 14px line star (stroke 2), `aria-pressed`, `aria-label` "Pin <room>" or "Unpin <room>". It shows when
  the row is pointed at or holds the keyboard focus (opacity 0 to 1); a pinned room's star always shows, filled in
  `--accent`. Hover `--hover`. Enter or Space toggles it.
- Pinned rooms form a group "Pinned" right under Home, in the order they were pinned, with the same head and fold
  arrow as the other groups; a pinned room also stays in its own group. Nothing pinned: no Pinned group.
- Only the group of the open room is unfolded (and Pinned); the other groups show only their head. Opening a room in
  a folded group unfolds that group. A group the user folds or unfolds by hand stays that way. While searching, every
  group shows its hits.
- Settings sits at the bottom of the side bar below a 1px `--line`, always in view; the menu scrolls above it.
- Stars and folds are saved with the settings that travel with the stick; without the helper they last while the
  window is open. Help gets a row for the star and one for Pinned, each showing its icon.
- Test: at 1600 x 1000 the whole menu fits without scrolling with one group open; the star is reached with Tab and
  toggled with Enter or Space; the star's contrast is at least 3:1 in light and dark. Reference: OmniKit
  `renderMenu()` in `app\OmniKit.html`.

## Follow the theme of the page that opened you (agreed 2026-12-15, BootBay W4, the user chose "A: ?theme= in links")
- Why: BootBay's Start runs on `http://127.0.0.1:<port>` and the apps and their What's new / How to install pages on
  the stick run on `file://`, so they cannot read each other's saved light or dark. Without help, a page that Start
  opens follows Windows or its own old choice, and the user sees light after dark.
- Start (through its helper) opens every page and app with `?theme=dark` or `?theme=light` in the link: a query, never
  in the `#`, so an app's own `#link` (such as `#cmd-network`) keeps working: `app.html?theme=dark#cmd-network`.
- Every app and every generated page reads it first, in the `<head>` script that sets `data-theme` before the first
  paint (no flash): `new URLSearchParams(location.search).get('theme')`, only `light` or `dark` (any other value is
  ignored). Order: the query, then the page's own saved choice, then Windows (`prefers-color-scheme`).
- The query wins for that visit only: the page does not save it as the user's own choice, so the app opened on its
  own (a bookmark) keeps the choice made inside the app. Pressing "Light or dark" in the app saves as usual and
  removes `?theme=` from the address (`history.replaceState`, keeping the `#link`), so a reload keeps that choice
  (as LensLoom 02d8be3). Without Chrome, Windows opens the file without the query: the page then uses its own choice.
- Test per app: open it with `?theme=dark` and with `?theme=light` while the saved choice and Windows say the other;
  the page must paint in the query's theme, and a bad value (`?theme=blue`) changes nothing.

## Single-key shortcuts and contrast themes (agreed 2026-12-02, PromptPrism; the user chose "Tools menu" after pictures)
- Why: WCAG 2.1.4 asks that a shortcut of one letter, digit or punctuation key that works on the whole page can be
  turned off, because speech input that types single letters can trigger it. Windows contrast themes (forced colours)
  must keep every state visible.
- Which keys the switch covers: only page-wide single keys: `/`, `?` and `T` in every app (TensorTailor also `1`-`4`,
  `j`, `k`, `c`, `w`). Never: keys with `Ctrl` or `Alt`, `Esc`, the arrow keys, Home and End in menus, tabs and lists,
  and keys that work only while one control has the focus (an editor stage's `+ - 0 1`, a calculator, Space or Enter
  on a list row): WCAG 2.1.4 does not cover them.
- Place: the ☰ Tools menu, right under "Light or dark": `button.btn` `role="menuitemcheckbox"` `aria-checked`, the
  Lucide "keyboard" line icon (ISC), the label "Single-key shortcuts" and an On/Off chip `.sw-state` (`aria-hidden`,
  `margin-left: auto`; on = `--accent` / `--accent-text`, off = `--sunken` / `--muted`, 11px, 600, radius 99px). A
  click flips it, closes the menu and puts the focus on the ☰ button (like "Light or dark"), and a toast says the new
  state and where to turn it back.
- On by default (nothing changes for current users). Stored as `<prefix>-keys` = `off` (no entry = on) with
  `safeGet` / `safeSet`; the keydown handler reads it on every key press, so a change works at once.
- While off, the page names none of those keys: the `<kbd>/</kbd>` in the search box, the `<kbd>T</kbd>` beside "Light
  or dark" and the "(/)", "(?)", "(T)" in titles are hidden or left out; in Help the rows of those keys are hidden and a
  line says "Single-key shortcuts are off. Turn them on in the Tools menu (☰)."
- Help: a row "Single-key shortcuts" with the icon (Menu section) and the line above the key list.
- Contrast themes: copy the `@media (forced-colors: active)` block of `house-style.css` unchanged
  (`check_house_style.py` warns when a copy misses or changes a shared rule, since 2026-12-04). Then add the app's
  own block for: elements whose colour IS the content (colour swatches, a picked colour, a status dot, a chart
  legend): `forced-color-adjust: none`, and inside a chosen item also its colour again with `!important` (the shared
  block clears every background inside a chosen item; PromptPrism's "not applied yet" dot in the chosen editor tool);
  focus marks drawn with box-shadow: an `outline` in `CanvasText`; app-only buttons and fields without a border of
  their own (an editor's tool rail, a history list); any state shown only by a background colour that the shared
  block does not reach. The shared block already outlines focused fields and the search box (their accent border
  becomes the theme's one colour). Status colours need a word or an icon as well: a contrast theme makes them alike.
- Test: real CDP key presses (`Input.dispatchKeyEvent`): with the switch off, `/`, `?` and `T` do nothing while
  `Ctrl` + `Enter` and `Esc` still work; after a reload it is still off; the hints are hidden. Contrast: CDP
  `Emulation.setEmulatedMedia` with `forced-colors: active` in light and in dark: the chosen item's background differs
  from an unchosen one, a button has a 1px border, a focused element's outline is not `none`, and a swatch keeps its
  colour. Take pictures of both themes.
- PromptPrism has it first (2026-12-02); TensorTailor, GlyphGarage and LensLoom move to it in their own chats.

## Converters (two boxes that fill each other)
- `.conv`: two equal columns (`repeat(2, minmax(0, 1fr))`, gap 16px). Each box: a head row (label 600 on the left,
  a Copy button on the right, disabled while the box is empty), a textarea (min-height 150px, `--sunken`, 1px
  `--line`, radius 10px, padding `10px 12px`; on focus an `--accent` border and `--panel`; codes in `--mono` 15px)
  and a note line below it (12.5px `--muted`, min-height 20px, `aria-live="polite"`).
- Typing in one box fills the other. The page's filter and group buttons are hidden in this view (`data-views`).
- Never drop input silently: the note names every character or code that has no translation.

## Number boxes (several bases or units that fill each other)
- One row per box: `grid-template-columns: 150px minmax(0, 1fr) 70px` (name with a `--muted` 11.5px `--mono` sub
  line such as "base 16 · 0x", the box, Copy). Box: textarea `rows="1"`, `--mono` 15px, min-height 46px, no resize;
  it grows with its text (height = scrollHeight, also from a `ResizeObserver` via `requestAnimationFrame`), and
  Enter adds no line. One `aria-live` note under all boxes; a box with wrong input gets a `--tight` border and the
  note names every wrong character.
- A code in a table that copies itself: a `<button class="kb">` that looks like a code tag (`--sunken`, 1px `--line`,
  radius 6px, 12.5px `--mono`) and lights up like a tile on hover; it copies the text without spaces. Use it when a
  row has several codes, instead of one Copy per row.
- Small tables inside a panel use their own class (not `.tbl`): the page filter works on every `.tbl tbody tr`.
- Never name a class after a page part (`.wrap`, `.top`, `.side`, `.content`, `.card`): it takes that part's layout.
- A choice inside a tool view (for example the kind of unit) looks like the group chips but has its own class
  (`.kchip`, `aria-pressed`): `.chip` is wired to the page filter.
- Unit converter: From and To each have a number box above a `<select>` of units (US and UK named once: "Pint (UK)
  (pt)"), `=` between them, and below them a list of the value in every unit of that kind, with From and To marked.

## Drawn codes (Morse)
- Dots and dashes as round marks in `--accent`: dot 6×6px, dash 16×6px, radius 3px, gap 3px; the text form (`.-`)
  below them in `--mono` 12px with letter-spacing .12em; tile grid `minmax(104px, 1fr)`. The marks are
  `aria-hidden`; the tile's label says the code as text.

## Sound controls
- A row (`.snd`, flex, gap `10px 16px`): a filled **Play** button (`--accent`, `--accent-text`, 34px high, radius 9px),
  plain buttons (`--panel-2` + `--elev`: Stop, Save as …), range sliders with their label and an `<output>` that
  shows the value (`accent-color: var(--accent)`), and the item that plays now in `--accent` (aria-hidden).
- Never a surprise sound: sound starts only on a click; a "Sound on click" option is a toggle button
  (`aria-pressed`, off at the start). Play moves focus to Stop; at the end focus goes back to Play.
- Make sound in the page (Web Audio, 5 ms fade in and out per tone); a saved sound file is built in memory and
  downloaded with a `blob:` link. Test the real download (cdp_test `"download"` step).

## Colours
- Colour tiles: grid `minmax(150px, 1fr)`, tile 104px high; on top a colour field (46px, radius 7px, inset `--line`
  ring so white shows on a white tile), the name 12.5px `--text`, the hex code like a main code. Inline
  `style="background:#…"` is fine under the house CSP (`style-src 'unsafe-inline'`).
- Several codes in one table cell (`display: flex; flex-wrap: wrap; gap: 4px 6px`) instead of one column each, so the
  table fits 960 px; each code is a self-copying `.kb` that keeps its spaces (`rgb(0, 128, 128)`).
- Colour converter: a wide preview with white and black text on the colour and `<input type="color">` beside it
  (Chrome's picker), then number-box rows with single-line inputs; a refused box gets `aria-invalid="true"`.
- Contrast results: Pass / Fail as a word with ✓ / ✗ in `--perfect` / `--tight` (never colour alone); a ratio is cut
  off at 2 decimals, never rounded up to a pass. Short column heads (AA, AA large …) with `white-space: nowrap`.

## Compare (text diff; GlyphGarage, app-only, 2026-11-27)
- Removed and added lines use app-only tokens `--diff-del*` / `--diff-add*` (line, number cell, changed word, ink) in
  all three token blocks, solid colours in dark (no stacked rgba): never the status tokens, because removed is not a
  fault. Never colour alone: a − / + mark cell plus `.sr-only` "Removed" / "Added", changed words as `<del>` / `<ins>`
  with a 1px underline. Light: add `#dcf5e3 #c3ebcf #9fdcb2 ink #11672b`, del `#fde5e1 #f9cfc8 #f3aca2 ink #922017`;
  dark: add `#16301f #1d4029 #24653a ink #6ee59a`, del `#371b1b #4a2322 #7a3330 ink #ff9a90` (all text 4.5:1+).
- The table of changes scrolls in its own box (`position: relative; overflow: auto`): without `position: relative`
  the `.sr-only` texts of a wide table widen the whole page. Column heads for screen readers are zero-height `<th>`
  with a `.sr-only` span, never a `.sr-only` `<thead>`.

## Calculator (like the Windows 11 calculator, Standard and Scientific)
Reference: GlyphGarage, Convert page (2026-11-26, checked against the real Windows 11 Calculator and its source).
- A panel with a head row (h2, real tabs **Standard | Scientific** (`.seg`, remembered), `--muted` sub line, a Deg /
  Rad / Grad segment of `aria-pressed` buttons when the page has trigonometry, and **Hide calculator** / **Show
  calculator** with `aria-expanded`, remembered), then a wrapping flex
  row: the device (`flex: none`, 360px) and a History | Memory side panel (`flex: 1 1 300px`, real tabs), so in a
  small window the side panel moves under the device instead of getting narrow.
- Device: padding 12px, radius 16px, its own app-only tokens `--cx-*` in all three token blocks (body, number keys,
  function keys, key ring, drop shadow, top highlight in dark, display background).
- Display: fixed height 118px (it never grows, so the keys never move), radius 11px, 1px `--field-line` border,
  `--accent` on focus. Two lines, right-aligned: the **small line** (13px `--muted`, one line, shrinks to 11px, then
  starts with …) holds the calculation so far (`0.3333333333333333 ×`); the **big line** (a read-only input, 600 36px
  `--display`, tabular figures, shrinks to 18px to fit) holds only the number typed now, the value of a function
  (√(9) → 3), the answer, or a short fault ("Cannot divide by zero"; the keys that need a number turn grey until C,
  CE or a digit). A Copy icon sits left of the big line; Copy gives the plain number without thousands commas.
- Keys: a 4-column grid, gap 5px, key 52px high, radius 8px. Three shades: digits `--cx-num` (600 19px `--display`),
  functions (% CE C ⌫ ¹/ₓ x² √x ±) `--cx-fn` (600 15px `--font`), operators `--cx-fn` in `--accent` (500 23px); `=`
  filled `--accent` / `--accent-text`. Pressed or keyboard-lit (`.down`, 120 ms): 1px down. Above the keys a memory
  row MC MR M+ M− MS (30px, transparent, MC and MR disabled while the memory is empty). `mousedown` is prevented so
  the display keeps its focus.
- Behaviour as in Windows: 16 significant digits shown and at most 16 typed; = again repeats the last operation;
  a new operator replaces the last one; ⌫ never removes an operator; MR or an answer is replaced by the next digit.
  Keyboard: digits, + - * / % ^, Enter or =, Backspace, Esc (C), Delete (CE), F9 (±), R, Q and @; Ctrl + V pastes a
  number or a calculation.
- Scientific: the device 452px, a 5-column grid, keys 46px, 35 keys in Windows' order (2nd π e C ⌫ / x² ¹/ₓ |x| exp mod
  / ²√x ( ) n! ÷ / xʸ 7 8 9 × / 10ˣ 4 5 6 − / log 1 2 3 + / ln ± 0 . =). **2nd** (`aria-pressed`, filled `--accent`
  while on) swaps the first column for x³, ³√x, ʸ√x, 2ˣ, logᵧx and eˣ; one clear key shows CE while a number is typed.
  Above the memory row two flat buttons: **DEG** (each click goes to RAD, GRAD, DEG; one angle setting with the head
  row's Deg / Rad / Grad, which are segment buttons with the soft accent, see "Toolbar") and **F-E** (`aria-pressed`). 32 digits; the big line may shrink to 13px. The small line marks
  the unit of a trig function as Windows does (sin₀ degrees, sinᵣ radians, sin₉ gradians), with a spoken copy ("sin
  degrees (30)") in an `.sr-only` live region. In a narrow window History | Memory moves under the device.
- Scientific menus (under the memory row): two flat disclosure buttons **Trigonometry** and **Function** (32px, icon,
  chevron that turns, `aria-expanded` + `aria-controls`). Each opens a panel over the top keys (`--panel`, `--pop`,
  radius 12px, padding 6px, keys 78 × 42px): Trigonometry `2nd sin cos tan / hyp sec csc cot` (its own 2nd and hyp,
  `aria-pressed`, keep the panel open; the keys change to sin⁻¹ …, sinh …), Function `|x| ⌊x⌋ ⌈x⌉ / rand →dms →deg`.
  One panel at a time; it closes after a function, with Esc, a click outside or when the focus leaves; opened with
  the keyboard the focus goes to its first key and Esc returns it to the button. Standard has no menus.
- Programmer (GG 37, like Windows 11 Programmer): the tab **Programmer** after Scientific; the same 452px device and
  5-column pad (46px keys, Windows' order `A « » C ⌫ / B ( ) % ÷ / C 7 8 9 × / D 4 5 6 − / E 1 2 3 + / F ± 0 . =`;
  digits outside the base and `.` grey). Under the display four rows HEX DEC OCT BIN (`role="radio"`, label 600 12px
  `--muted`, value 13.5px `--mono`; the chosen one has a 3px `--accent` bar and an accent label; a click chooses the
  base to type in; Copy icon on hover/focus); BIN keeps room for two lines so nothing moves. Then a row: real tabs
  **Keys | Bits** and a flat word-size button (QWORD → DWORD → WORD → BYTE). The menus row has **Bitwise** (panel of
  keys AND OR NOT / NAND NOR XOR) and **Bit shift** (a radio list of the four shift modes, drawn once so arrow keys
  keep the focus; « » become RoL RoR in the rotate modes). **Bits** replaces the pad by 64 bit buttons in 4 rows of 4
  groups (mono 600 19px, a 1 in `--accent`, bits above the word size grey and disabled, the bit number under every 4th
  bit, one tab stop with arrow keys), exactly as high as the pad. A 64-bit BIN answer shows on two lines over the
  (then transparent) input. The angle unit is hidden. Keys of Windows (`& | ^ ~ < > . \`, A–F, F9) but none of its
  F-keys for base and word size (the browser's). Engine: whole numbers in two's complement, every result wraps; Windows'
  rules (÷ and % toward 0, shift ≥ word size has no result, precedence × ÷ % Lsh Rsh > + − > AND NAND NOR > OR XOR;
  a word-size change keeps what was already worked out); tested against Python's integers and Windows' own answers.
- Rules taken from Windows' own engine (microsoft/calculator, MIT: rules only, no code): numbers written by its
  NumberToString (P = 16 or 32: below 1 the zeros after the point count, an exponent past two leading zeros, `1.e+400`);
  a digit after ) multiplies; equal precedence goes left to right; replacing an operator by a higher one keeps what was
  worked out, in brackets; = again repeats the operation worked out last; % is Y/100 after × ÷, else X × Y/100 (alone:
  0); x mod 0 = x; MS / M+ / M− finish the typed number. Keys that the browser uses itself (F3, F5, Ctrl + G/N/R/P/L)
  keep their job. An answer always matches the calculation that the small line shows.
- History and Memory: lists of right-aligned buttons (calculation 13px `--muted`, answer 600 20px `--display`),
  newest first, at most 20, max-height with its own scroll; a memory row shows MC / M+ / M− on hover or focus; an empty
  text says how to fill it; **Clear history** / **Clear memory** go with the tab. Kept in `localStorage` via safeGet /
  safeSet, read with try/catch and every entry checked (broken data = empty list).
- Calculations are read by the page's own parser, never `eval` / `new Function` (the house CSP blocks them anyway);
  exact apps calculate with BigInt fractions and test against a second implementation (Python `fractions`).

## Clocks (time zones)
- A card per city (grid `minmax(210px, 1fr)`): name 13px 600 with a × remove button (`aria-label` "Remove …"), the
  time `--mono` 600 26px in `--accent`, under it the same time on the 12-hour clock (`--mono` 600 13px `--text-2`,
  "9:07 PM"), then date, the zone's own name from `Intl` ("Central European Standard Time") and offset lines 12px
  `--muted`; the user's own zone is marked like a current card (`--accent-soft` + `--accent-ring`), not removable, and
  has no "Here:" in its title (a `.sr-only` ", your own zone" for screen readers). Cards go in time order by their UTC
  offset now: behind the user on the left, their own zone, ahead on the right (same offset: order added); redraw when
  it changes.
- A converted time uses the same cards, static and as buttons (a click copies "2026-11-16 03:07"): In = To side by
  side (a small uppercase tag "In" / "To", To marked), and the same moment in every city below, in time order.
- Explain the clock words once on the page: UTC never changes; the user's zone in winter and summer (computed);
  24-hour and AM / PM (AM before noon, 00:30 = 12:30 AM, 12:00 = 12:00 PM); times come from the PC's clock.
- A running clock changes just after each whole second of the PC (`setTimeout` to the next second, not a plain
  1000 ms interval) and only while its page is shown. Times come from `Intl` only, never a typed offset rule.

## Timers (countdown cards; agreed 2026-12-03, GlyphGarage Timer; the user chose it after pictures)
- An extension of the clock card: grid `minmax(260px, 1fr)`, gap 10px, card padding `14px 16px`; name 13px 600 with
  a × remove button ("Remove Tea"); the time left `--mono` 600 40px in `--accent` (not `aria-hidden`, no
  `aria-live`); one line 12px `--muted` ("Rings at 14:35 · sound on", "Paused · 4 min 10 s left"); then a button row
  (gap 6px, small buttons `--ctl-sm`): the main action filled (`.pbtn`: Start, Pause, Stop sound), the rest `.sbtn`.
- A running card is marked like a current card (`--accent-soft` + `--accent-ring`). A card whose time is up: an inset
  2px `--marginal` edge, the time in `--marginal`, and a status label "Time is up" with a bell line icon (Status
  labels, `.warn`), never colour alone; a forced-colors border.
- Above the cards a form card: Name ("e.g. Tea"), Hours, Minutes, Seconds (84px number fields), quick-time chips
  (`.kchip`, pressed when the fields match), and one filled button that adds AND starts ("Start timer"). Below the
  cards the options as check boxes with their text, and a small "Test sound" button.
- Announcements go to two live regions in the page frame (polite, and `role="alert"` for "time is up"), so they are
  heard on any page. Focus stays on the card when a button changes (Stop sound → Dismiss, Dismiss → Start); Remove
  moves focus to the next card, else the previous one, else Name.
- Check: 1600 and 1100 px, light and dark; at 1100 px the chips wrap under the fields and the cards go two per row.

## Stopwatch (one big clock card with a laps table; agreed 2026-12-03, GlyphGarage Stopwatch, layout "B" after pictures)
- Two cards side by side like "Form and result side by side" (`minmax(340px, 5fr) minmax(0, 7fr)`, gap 16px, one
  column at 1180 px or less; not sticky): left the clock card of "Timers" (state word as its name: Ready, Running,
  Paused; the time `--mono` 600 in `--accent`, `min(56px, 13cqi)` on a card with `container-type: inline-size` (so
  `100:00:12.34` fits a narrow card; the grid items get `min-width: 0`), `MM:SS.cc`, cut down to hundredths; one line
  "Lap 6 · 00:24.45 so far"; buttons Start/Pause filled, Lap and Reset `.sbtn`, off with `aria-disabled` and a click
  guard), marked as a current card while it runs. Right "Laps": Copy as CSV and Save as CSV above a table Lap · Lap
  time · Total, newest at the top, the times as copy chips; with two or more different laps every fastest lap gets a
  `.good` and every slowest lap an `.info` status label with the word, never colour alone; each chip's name says its
  lap and column ("Copy lap 3 time, 01:05.80"); an empty state before the first lap.
- The display runs on `requestAnimationFrame` only while its page shows; the time comes from a monotonic clock in
  memory and a wall-clock start in storage (written only on a click), so F5 carries on and a clock change does not
  jump. CSV: `Lap,Lap time,Lap (s),Total,Total (s)`, oldest first, CRLF. Laps are stored cut to hundredths, so the
  lap times add up to the total exactly; a pause keeps whole milliseconds (the monotonic clock has fractions); after
  F5 a running one never shows less than its last lap.
- Check: 1600 px two columns with level tops, 1181 px two columns with `100:00:12.34` inside the card, 1100 px one
  column, light and dark, no horizontal scroll.

## Pomodoro (a phase card with round dots beside its settings; agreed 2026-12-03, GlyphGarage Pomodoro, layout "A" after pictures)
- Two cards side by side like "Stopwatch" (same grid, one column at 1180 px or less): left "Now" = the clock card of
  "Timers" with the phase as its name ("Work", "Short break") and, at the right end of that head line, the place in
  the round ("Session 3 of 4", "2 of 4 done"; 12px, weight 400, `--muted`); the time in `min(56px, 13cqi)` like
  "Stopwatch"; one line ("Rings at 18:14 · then a short break (5 min)"); a row of DOTS, one per step of the round:
  12px circles (`flex: none`, `box-sizing: border-box`, gap 8px), done = filled `--accent`, the current one = a 2px
  `--accent` ring, the rest = a 2px `--line-2` ring; the row is `role="img"` with its words as `aria-label` ("Work
  session 3 of 4"); in forced colours CanvasText and Highlight (`forced-color-adjust: none`). Give the dot states
  app-own class names (`po-done`, `po-now`): a generic `.now` or `.done` may already style something else (it made
  the current dot an oval once). Then the button row (main action filled) and a count line 12px `--muted`.
- A phase that ended and waits for a click is marked like a timer whose time is up (`--marginal` edge, status label
  with the bell and words such as "Time for a break"); the tab title says "Time is up: Work".
- Right "Settings": the rule in one sentence ("A change applies from the next session or break; the one that runs
  now keeps its time."), then rows label | 84px number field + unit in a two-column grid (`max-content
  max-content`, gap 10px 12px; label 600 13px, unit 13px `--muted`). On change all fields are checked together: each
  wrong field gets `aria-invalid`, the note under them names the field just changed (else the first wrong one) and
  is read aloud, the right fields apply at once, and the focus never moves. Then the check boxes in one column, with
  a small "Test sound" button beside "Ring with a sound".
- Check: 1600 px two columns, 1181 px two columns with "3:00:00" inside the card, 1100 px one column, light and dark,
  every dot 12 × 12 px.

## File panes (two folders side by side; agreed 2026-12-03, GlyphGarage Files, the user chose it after pictures)
- Two equal `.nb-panel` panes (`minmax(0,1fr) minmax(0,1fr)`, gap 16px, `align-items: stretch`), two columns at
  every PC width (1100 px checked). The ACTIVE pane (last clicked or focused) gets an inset 2px `--accent-ring` on top
  of `--elev`; copy and move always go to the other pane.
- Pane head: `h2` ("Left", "Right"), then the folder path as small text buttons (`nav` with an `aria-label`, `›`
  between parts, 13px `--muted`, the last part 600 `--text`, overflow hidden), then `Up` (arrow-up icon) and
  `Choose folder…` (`.sbtn.small`). At 1280 px or less the path moves to its own row under the head.
- List: a `.mt` table in a scroll box (max-height 420px, `--panel`, radius 10px, 1px inset `--line` ring, sticky
  head on `--panel`, cells `6px 10px` 13px): check box | Name (16px folder icon in `--accent`, file icon in `--muted`,
  ellipsis, the full name as `title`; the name cell gets `width: 100%; max-width: 0` and a flex span INSIDE it, never
  `display: flex` on the `td`, which breaks the row lines) | Size (right, `--mono` 12.5px) | Modified (`--mono`
  `YYYY-MM-DD HH:MM`, at 1280 px or less only the date with the full value as `title`). A folder shows "—" where
  a value does not exist. Selected rows `--accent-soft`; the keyboard row a 1px `--accent` line top and bottom.
  Sort by a click on a head (▲/▼, `aria-sort`), folders first, natural order.
- Pane foot (12px `--muted`, flex, pushed to the bottom): "2 of 9 selected · 8.1 MB" and a per-pane button such as
  `Deleted (3)` (`.sbtn.small`, `aria-disabled` at 0).
- Empty pane: `.empty-state` that fills the pane, ONE sentence in a `<p>` (a bare `<b>` in a flex box becomes its own
  item) and the main button (`.pbtn`), for example "Choose folder…" or, when the browser needs a new OK, "Allow
  access" with "Choose another folder…".
- Action bar under the panes: `--panel-2` + `--elev`, radius 12px, padding `12px 16px`: a short line of what is
  chosen ("**2 files** selected on the left"), the main action `.pbtn` ("Copy to right →"), the others `.sbtn`; the
  direction words hide at 1280 px or less (`aria-label` keeps them), so the bar stays on one row at 1100 px. Under it
  one info `.note` with what the user must know (limits, where deleted things go).
- Check: 1600 and 1100 px, light and dark, no sideways scroll, the action bar on one row, row lines unbroken.

## World map (time zones)
- One box with a fixed shape (`aspect-ratio`, here 3600 / 1640 = 84° N … 80° S, equirectangular), radius 10px,
  `--elev`. Inside: an SVG for what may scale (land, lines with `vector-effect: non-scaling-stroke`, night) and
  HTML on top, placed in %, for what keeps its pixel size (dots 5px, the sun, labels, the chosen ring).
- Colours are app tokens in all three token blocks (`--map-sea`, `--map-land`, `--map-night`, `--map-grid`,
  `--map-dot`, `--map-sun`); night is one semi-transparent layer per sun height (0°, -6°, -12°, -18°), so twilight
  darkens step by step. Check in dark that the night still shows.
- Many small dots are not tab stops: a click picks the nearest one within 16px. The user's own items are real
  buttons with a label (name + time, `--glass`) and an `aria-label`; the chosen one gets a `--panel` label with an
  `--accent` ring. A label goes left of its dot only when its measured box would stick out on the right (again on
  every resize, `ResizeObserver`), never by a fixed longitude. A label may cover other dots: a mouse click within
  6px of a dot picks that dot, elsewhere the label's own item; Enter/Space (click `detail` 0) picks the label's item.
  Test clicks through `elementFromPoint` (what really lies on top), not by dispatching on the map. Update label text
  in place (keep the focus).
- Under the map: the chosen item's running clock (like a clock card), one line of facts, and action buttons; a
  caption says what the shading means. Shapes from public-domain data, simplified at build time; sky positions from
  published formulas, tested against known moments (equinoxes, solstices, equation of time).

## Date rows (dates, weeks, Unix time)
- A row of labelled boxes is a wrapping flex row (`align-items: end`, gap 10px) with fixed label widths (date 190px,
  time 150px, list 150px, number 120px, wide `min(360px, 100%)`), so a small window moves boxes to the next line
  instead of squeezing them. Boxes 40px high, 15px; a **Today** / **Now** button at the end of the row.
- Dates are written `YYYY-MM-DD`; a card with seconds leaves out the weekday so the date stays on one line, and keeps
  milliseconds (`.123`) in its text and its Copy. A table row of the chosen item (the week of the chosen date) gets
  `--accent-soft`, its first cell in `--accent` 600.
- Calendar rules come from the browser's own `Date` in UTC (leap years, days of a month), never a typed table; an
  input the date box lets through (year 10000) is named, never a page error.

## Settings and the Internet switch (an offline app that may go online)
- Off by default, enforced by the page, not only by code: the CSP `<meta>` names the only hosts (`connect-src`), and
  a script in `<head>` right after it adds a second `<meta>` `connect-src 'none'` while the switch is off. Policies
  only add up, so "on" = remember it and reload without that tag; "off" = add the tag at once. The build checks both.
- The top-bar status pill is a button that opens Settings: **Offline** neutral grey with a lock; **Online** in
  `--marginal` on `--marginal-soft` with a globe, so it is never missed. Settings is a `dialog.dlg` (also in the ☰ menu).
- The switch is a `.toggle` with `role="switch"` and `aria-checked`, plus a small On/Off chip (`aria-hidden`); its
  state sentence beside it. Turning it on shows a warning panel first (`--marginal-soft`, 3px `--marginal` left
  border): a table of every host with what for, when and what it sees (IP address and time), then a filled
  **Allow** and a plain **Cancel**. The table is built from the same host list as the policy; a test compares them.
- Under it, "What the page uses the internet for": one `dl` row per job with the data's date, when it was fetched,
  the last check, a fault in words and the next try; a manual "Get … now" button only while on.
- Data from the internet shows its age where the answer is, not only in a grey note: a label right under the answer
  (`--panel-2`, 1px `--line-2` ring, text colour, clock icon in `--accent`, date and time 600) such as "ECB rates of
  2026-11-16 · fetched 2026-11-16 18:08 from …" (no "today" or "3 days ago": the user reads the date), also
  offline; built-in data says so. The grey note and the card heading then leave the date out: one place only.
- Favourites in a card grid: a small star button at the card's top right (☆ / ★ in `--marginal`, `aria-pressed`, its
  own label), outside the copy button; `.fchip` buttons "★ Favourites (n)" / "All n" above the grid (never `.kchip`,
  which the kind buttons use). A maximum is said in a toast; starring in "All" keeps "All" in view; the focus stays
  on the star after the grid is drawn again.
- Requests: credentials omitted, no referrer, no cache, no redirects, a time limit, short JSON read as numbers only,
  back-off after faults, nothing while the page is hidden. Tests never reach the internet: intercept every request
  (CDP Fetch), answer with fakes, count them, and count requests the policy blocked.

## Colour choice (agreed 2026-12-30, OmniKit; the user chose "A" on a page with two labelled forms `D:\AI\tools\Ventoy2TB\plan\omnikit-colour-picker-2026-12-30.html`)
- Only in OmniKit, the one program (separate apps keep their one accent, section 5 of SKILL.md). Settings, card
  "Travels with you", the row **Colour** (hint "Menu, buttons and links") right under **Look**.
- A `.seg` group (`.seg seg-colours`, `role="group"`, `aria-labelledby` the row label) with one button per colour:
  a 10px round `.dot` (`aria-hidden`, a 1px `--line-2` ring) and the colour's name, so the name always shows, never
  colour alone. The pressed button is the normal soft segment (`--accent-soft`, `--accent` text, inset ring). The
  group wraps (`flex-wrap: wrap`) when the card is narrow.
- Each dot shows its colour in the theme on screen: tokens `--sw-<name>` in the light and both dark blocks.
- The colours: lime (the default: the base tokens) plus `:root[data-accent="<name>"]` sets in the light form, the
  dark `@media` form (`:root[data-accent="<name>"]:not([data-theme="light"])`) and `:root[data-accent="<name>"][data-theme="dark"]`.
  Each set gives the five accent tokens and the logo tokens. `check_house_style.py` checks every set like the main
  accent (4.5:1 or more, also on the soft fill). A colour must also stay clearly apart from the four status colours
  (OmniKit measured CIEDE2000 against them: bronze and copper were left out, too close to amber and red).
- The status colours never change with the choice; the boot menu (a picture theme) stays lime.
- Contrast themes: `.dot` gets `forced-color-adjust: none` and a 1px `CanvasText` border; inside the pressed button
  its colour again with `!important` (the shared block clears backgrounds inside a chosen item).
- Test: a click recolours at once in light and dark (computed `--accent`, `--logo-2`), the engine saves it, a reload
  keeps it, Lime removes `data-accent`; in forced colours the pressed dot keeps its colour; the page's colour list and
  the engine's list are the same.

## Picture editor (one dialog for picture tools)
Agreed 2026-11-20/21 (PromptPrism, mockup approved, then a second-model UI review). Reference: PromptPrism
`web/app.html` (`dialog#dlgEdit`, `ed-*` CSS).
- One big `dialog.dlg.editor` (`min(1560px, 96vw)` × 92vh) instead of one dialog per tool. Grid: tool rail 84px |
  tool panel 380px | preview `minmax(0, 1fr)` | history 220px. At 1280px or less the history goes under the panel
  (panel 360px, history row 210px, its tip box hidden); when the window is ALSO low (max-width 1280px and
  max-height 820px) the dialog is 96vh and the history row 140px. A wide, low window keeps 92vh and the column.
- Tool rail = a vertical `role="tablist"` (ArrowUp / ArrowDown, Home / End): tiles 72px high and `flex: none` (a 2-line name
  fits, every tile the same, the rail scrolls), a 22px line icon above an 11.5px name; a small `--marginal` dot on
  a tool with changes not applied yet. The card that opens the editor keeps quick buttons with the SAME icons.
- Preview: Before / Split / After (`aria-pressed`), a split line with a round grip (also arrow keys), Fit, 100%
  (one picture pixel on one screen pixel), − / + and the wheel, and a typed zoom percentage box.
- History column: Undo / Redo (icons), Original, a bin icon for Clear history… (a short question), the steps as a
  list (click = go back), a tip box that names Ctrl + Z / Ctrl + Y (wide windows only). The card's history uses the
  same icons with words and a hint line under its list ("No edits yet. …" and the keys).
- Footer: a state line (`aria-live`; "Not applied yet: …"), honest step progress for full-size work ("Step 2 of 3 …"
  plus seconds, never a fake percentage), Download "Download the …" (download icon), a filled Apply, Close `Esc`.
- Short button rows in a narrow panel never leave one button alone: a grid (ratios 3 per row; 2 + 1 full width).
  Presets too: a 2-column grid of equal cells, names centred (never one preset alone on a row).
Added 2026-11-23 (PromptPrism reviews of 2026-11-22/23, the owner's OK):
- Opening: the rail scrolls the chosen tool's tile into sight (only the rail, never the dialog) and the keyboard
  starts on that tile. Rail and panel show soft scroll shadows at an edge with more content.
- Split waits for a change: with nothing changed, the split line, its grip and the Before/After labels stay hidden
  (two equal halves say nothing); they appear at the first change. Tools with one view (Crop, Rotate, Four corners)
  show only the result and hide Before / Split / After.
- The checkerboard sits only behind the picture (where it is see-through), never over the whole stage. The same holds
  for every picture an app shows of the user's own file, also outside an editor (GlyphGarage's Base64 preview,
  PromptPrism's Picture card since 2026-12-05, the user's OK): one checkerboard rule shared with the app's editor,
  16px, the app's own `--panel` and `--line` (or `--panel-2`) tokens. A picture the app makes itself and that is never
  see-through (LensLoom's results) needs none.
- Sub-tabs inside a panel (Light & tone / Colour / Effects) fill their row (`flex: 1 0 auto`).
- A number box keeps Apply ready while you type in it: a grey Apply under the mouse would lose the click; the
  typed number counts on Enter, on leaving the box, or when Apply is clicked.
- Every tool panel ends with a Reset row (`.snd`, small secondary buttons): "Reset" puts that tool's settings back
  to the values the editor opens with; "Reset all" on a panel with tabs or groups, next to "Reset this channel" /
  "Reset this group". The picture and the history never change. Each Reset says what it did in one short toast
  ("Crop box reset.", "Rotation reset. New size: …") and clears the footer message; when there is nothing to reset
  it says so.
- Footer: the message has its own space (`flex: 1 1 260px`, it wraps to two lines) so the buttons stay on one row
  at 1100px. A hint in the footer (a practice hint, a reset note) goes at the first change, as every footer message.
Added 2026-12-05 (PromptPrism full check; the user chose "Alles" after pictures of each):
- Click to place (WCAG 2.2 2.5.7, single pointer): everything you can drag on a picture also works with two clicks,
  without holding the button down. A click on a handle (a corner of Four corners, a grip of a box) or on a box picks it
  up: it gets the `.picked` look (a 2px `--accent` outline plus a 3px `--accent-ring` halo; in the app's own
  forced-colours block `outline-color: Highlight`) and the footer line says what is picked up and what to do
  ("Corner 1 of 4 is picked up. Click on the picture where it belongs, or press Esc."). The next click anywhere else on
  the picture, also inside the picked box, puts it there (a box: its top-left corner goes there and it keeps its size;
  a grip: that corner of the box); a click on another handle picks that one up instead. A click on the same handle
  again or a tool change puts it down where it was. While something is picked up, `Esc` only puts it down: it stops
  the dialog's cancel, so it does not close the editor or open a question bar. A press that moves more than 4px is a
  drag, as before, and picks nothing up. The keyboard path (Tab to the handle, arrow keys) stays. Help and
  ACCESSIBILITY.md name all three ways.
- Question bars (Close with changes not applied, Clear history…, Load another picture?): the safe choice ("Keep
  editing", "Cancel") is the filled main button and has the focus; the choice that loses work ("Discard changes", "Clear
  history") is a secondary button with its plain words, never red alone (a contrast theme makes colours alike). While
  the bar is open it takes the place of the footer's buttons (Apply, Download), so the safe choice is the only filled
  button on screen.
Variant "One tool" (agreed 2026-12-04, LensLoom Edit picture; the user chose "B: rail with one tile" over "A: no
rail" after a picture, then "B2: grey plate" over "B1: faded grey"):
- An editor with one tool keeps the rail (84px), so the shape stays the same as a many-tool editor and a second tool
  needs no rebuild. Its one tile is a name plate, not a button: a `div` with `aria-hidden="true"` (the panel's own
  heading names the tool), no tablist role, not focusable, `cursor: default`, no hover; `--panel-2` background, a 1px
  `--line` border, icon in `--faint`, name in `--text-2`. Never the accent (accent = the chosen tile of a real rail)
  and never a faded or half-transparent look (that reads as "disabled", and it was hard to read in dark).
- With a second tool the plates become the normal tablist tiles above.

## Status labels (agreed 2026-11-29, LensLoom)
- A status fact is a word plus a line icon in the status colours (rule 3), never colour alone and never a text mark
  (✓ i ! ✕: a plain "i" looked like a typo to the user) or an emoji (⚠).
- `.tag`: inline-flex, gap 6px, padding `1px 8px`, radius 6px, 12.5px weight 600; colour `--<status>` on
  `--<status>-soft`. The icon is the shared `.ic` (stroke 1.8) at 14px, as GlyphGarage's `.pill .ic`.
- Four kinds, one icon each (24px viewBox), kept in one map in the page's script:
  - good (`--perfect`): tick `M5 12.5l4.5 4.5L19 7.5`;
  - information (`--good`): circle r 9 plus `M12 11v6M12 7.5h.01`;
  - warning (`--marginal`): triangle `M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z`
    plus `M12 9v4M12 17h.01`;
  - fault (`--tight`): circle r 9 plus `m15 9-6 6M9 9l6 6`.
- A label on a tinted item (agreed 2026-12-05, TensorTailor review): the `-soft` fill is see-through, so on a selected
  or current row with an accent tint (`--accent-soft`, or TensorTailor's 17%-to-6% row gradient) a status label or chip
  falls to about 3.9-4.3:1 on a white panel (TensorTailor: 3.9:1 light, 4.0:1 dark), in light AND dark. Inside such an item the label keeps a solid `--panel` under its own
  fill: `background: linear-gradient(var(--x-soft), var(--x-soft)), var(--panel)`, so it stays at 5.0:1 or more and
  looks the same as on a card. TensorTailor keeps each chip's fill in `--chip-fill` and has one rule
  `.row[aria-selected="true"] .chip:not(.lms)` for it, with the test `tools/test-row-chips.json`. A script cannot see
  whether a label sits inside a tinted item, so this is point 12 of `review-checklist.md`, not a check.
  Small grey glyphs on such a row (a favourite star, a ↗ link) have no fill of their own: `--faint` falls to about
  4.0:1 there in light and dark, so inside the tinted item they use `--muted` (TensorTailor: 4.8:1 light, 5.4:1
  dark; test `tools/test-contrast-row.json`, measured 2026-12-06).
  - neutral fact (`.tag.plain`, agreed 2026-12-04, BootBay GUI review): a fact that is neither good nor bad, such as
    "Read-only" or "No administrator rights". `--text-2` on `--sunken` with a 1px inset `--line-2` ring (no status
    colour: "read-only" is not a success). Icon: eye `M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z` plus circle
    r 3. A label that warns about a change ("Writes to this stick · asks first", "Changes this PC") stays `warn`.
  - feature labels (agreed 2026-12-04, GlyphGarage Public DNS; the user chose it after pictures): several neutral
    facts about one item ("Malware", "Ads", "Trackers", "Adult sites", "Encrypted only") are `.tag.plain`, each with
    its own Lucide icon (downloaded, never drawn by hand) that shows the meaning, in one map in the script (GlyphGarage
    `PD_IC`). A fact that says "none" ("No filtering", "Not stated") is `.tag.plain.faint`: `--muted` text, no
    background. Several labels wrap in a flex row with gap `4px 6px`; a short note under them is 12.5px `--muted`.
- Help has a row for each kind, built from the same map (for example `<span data-tag="ok">Good</span>` filled at
  start), so Help and the page never differ.
- Reference: LensLoom `web/app.html` (`MARK`, `tag()`). Not aligned yet: TensorTailor's `.tag` (no icon) and
  GlyphGarage's "⚠" text warnings; align them when that app is next changed, with the user's OK.

## Photo tiles (agreed 2026-11-29, LensLoom Train)
- For a set of photos the user works through one by one (pick, sort, caption). Reference: LensLoom `web/app.html`
  (`.ph`, `photoTile()`, Train view, Photos step).
- Grid `repeat(auto-fill, minmax(190px, 1fr))`, gap 12px (4 per row at 1600 px, 2 at 1100 px with a 300px side
  column). Groups get an `h3` with a `--muted` count ("8 photos"); an empty group shows an `.empty-state` that says
  what belongs there.
- Tile: `--panel-2` + `--elev`, radius 10px, `overflow: hidden`, a flex column. The photo is a preview from the
  server, `aspect-ratio: 4 / 5` and `object-fit: cover` on the `img` itself (on its box, a tall photo would stretch
  the box), `loading="lazy"`, `alt=""` (the name and caption are next to it).
- A tick box at the top left on the photo: 28px `--glass` square, radius 7px, `--elev`, a 16px checkbox with
  `accent-color: var(--accent)` and its own `aria-label` ("Tick <name>"). A ticked tile gets a 2px `--accent` inset
  ring drawn by `::after` on top of the photo (a ring on the tile itself hides under the photo).
- Under the photo (padding `8px 10px 10px`, gap 6px): the file name 11.5px `--mono` `--muted`, one line with an
  ellipsis and the whole name as `title`; beside it a small `select` (28px, 12px) for the photo's group; then the
  text box (`textarea.fld`, 4 rows, 12.5px/1.45), and a note line for a status label ("No caption yet") that is
  hidden while empty. Every field has a `name` and an `aria-label` with the photo's name.
- Actions for that one photo (agreed 2026-11-29, LensLoom Captions step: "Ask the AI", and "Undo" after it) are small
  secondary buttons (`.sbtn.small`) in one row under the text box (flex, wrap, gap 6px), before the note line. A
  button that works for a while keeps the focus: `aria-disabled="true"` with the grey look of a disabled button and a
  label that says it works ("Asking the AI…"), never `disabled` (that drops the focus). In a read-only folder the row
  is left out. The tick box and the group `select` belong to the step where they act (not every step shows them).
- Ticked photos show a bar at the bottom of the list (`position: sticky; bottom: 0`, `--panel`, `--pop`, radius 12px)
  with the count, the fields and the buttons of the action, and a hint line that says what the action does.
- Tick all (agreed 2026-11-29, LensLoom Photos step; the user chose one button over one per row, after pictures): a
  small secondary button (`.sbtn.small`, tick-box line icon) at the right end of the list's header line (beside the
  set's name and count; `margin-left: auto; align-self: center`), labelled with what one click does: "Tick all 30
  photos", or "Untick all" when every photo shown is ticked (then it removes only those ticks; ticks in other sets
  stay). Hidden while no photos are shown. The focus stays on it, and its label follows ticks made by hand.
- Check: equal photo heights within a row (measure the `img` boxes), no horizontal scroll at 1600 and 1100 px, light
  and dark.
- Small tiles with a role list (agreed 2026-12-12, PromptPrism Refine "Reference pictures", the user chose design A
  with them marked): for a few pictures (at most 4) that each tell the AI one thing. Grid
  `repeat(auto-fill, minmax(132px, 1fr))`, gap 10px; the photo `aspect-ratio: 4 / 3`; no file name line (its name is
  the photo's `title`). In place of the caption one small `select` (28px, 12px, full width, padding `6px 8px 8px`)
  with what the picture shows ("General", "Light and mood", "Framing", …) and an `aria-label` "Picture N: what it
  shows the AI". Removing is a 28px icon button at the top right on the photo (`--panel`, `--elev`, radius 7px, an ✕
  icon) with an `aria-label` that names the number and the file; after it the focus goes to the next tile's button,
  or to "Add pictures…". Under the grid a row of small buttons ("Add pictures…", "Use <other stage>'s picture"); an
  empty grid takes no room. A model that cannot read pictures: a red hint line under the row says so before anything
  is sent. In a contrast theme each tile gets `border: 1px solid CanvasText`. Reference: PromptPrism `.rf-refs`,
  `rfRenderRefs()`, test `tools/make-test-refine.mjs`.

## Sample grid (agreed 2026-11-29, LensLoom Train; the user chose the order after pictures of a long grid)
- For pictures made at several moments with the same prompts (a training's checkpoints): one ROW per moment, one
  COLUMN per prompt. Grid `76px repeat(N, minmax(0, 200px))`, gap `10px 12px`; column heads 12.5px weight 600
  `--muted` ("Close-up", "Half body", "Full body"); the row head in `--mono` 12.5px weight 600 `--text-2` ("Step 750").
- The NEWEST row is at the top (the user: no scrolling to the newest during a long run); while it runs, a waiting row
  for the next moment comes first: dashed `--line-2` boxes, radius 10px, `--faint` 12px text ("in about 20 min").
  Every grid of the same pictures (LensLoom Train and Pick the best) uses the same order.
- Pictures: square (`aspect-ratio: 1`, `object-fit: cover`) when the pictures are square; pictures of another shape
  (LensLoom Pick the best, 768 × 1024) keep that shape (`aspect-ratio` from their width and height, also for the
  waiting boxes), so a crop never cuts off a head or feet. Radius 10px, `--panel-2` + `--elev`, at most 200 px
  wide (wider made 10 rows far too long), `alt` with the prompt's column and the row ("Close-up at step 750").
- An action per row (agreed 2026-12-01, LensLoom Pick the best "Keep"): a `.sbtn small` with its line icon UNDER
  the row head's label (row head `flex-direction: column`, gap 8px, the button in the app font 600 12.5px, not mono),
  `aria-label` naming the row ("Keep Step 500"); its result goes to one `aria-live` line under the grid, which takes
  the focus. Columns of another kind (one prompt at several strengths) come from a `.seg` switch above the form
  ("Columns: Prompts | Strengths"); the column heads then name the value ("Strength 0.80").
- Check: the newest row first, no horizontal scroll at 1600 and 1100 px, light and dark. Reference: LensLoom
  `web/app.html` (`.smp`, Train steps 4 and 5).

## Picture library and side-by-side compare (agreed 2026-12-05, LensLoom Gallery and Compare; the user chose design "A" after two designs side by side, then approved pictures of the built views)
- **Library** (every file an app made, to look back at; LensLoom Gallery): Photo tiles (above) with three changes:
  the picture is a button (`zoom-in` cursor) on `--sunken` with `object-fit: contain` in the 4:5 box, so an 8:1
  picture never becomes a stripe; the lines under it are facts, not fields (line 1: model and strength in 600 12.5px
  `--text-2`, the time `--mono` `--faint` at the right; line 2: the start of the prompt, 12.5px, two lines with an
  ellipsis and the whole text as `title`); a picture of another kind (an edit) has a neutral `.tag.plain` with its
  line icon on the picture ("Edit"). Day headings (`h3`, "Today · 5 December", the count in `--muted`), newest first,
  with a Newest first / Oldest first `select`, a search box and the Long lists chips ("All n" and one per kind). A
  file without its settings still shows ("No settings file"). The tick box sits above the picture button
  (`z-index: 2`), so a click on it ticks instead of opening.
- **Favourites in a library** (agreed 2026-12-05, LensLoom; built from "Favourites in a card grid"): one ☆ / ★
  state per picture, kept in the picture's own settings file (LensLoom: `"favorite": true` in its JSON file, so the
  star travels with the picture and a deleted picture loses it), shown in three places:
  - on a tile: `.ph-star` 28px at the picture's top right (`right` / `top` 8px, `z-index: 2` like the tick box at the
    top left, `--glass` with `--elev`, radius 7px; ☆ in `--muted`, ★ and hover in `--marginal`), `aria-pressed` and
    its own label with the file name ("Make … a favourite" / "Remove … from your favourites");
  - in the picture window head, before ← →: a 30px `.dlg-x` star (18px glyph, ★ in `--marginal`), only when the
    window was opened from the library;
  - on every Compare picture: the same `.ph-star` at the picture's top right (the column is `position: relative`).
  - Above the library: an `.fchip` "★ Favourites n" before the kind chips. It combines with a kind chip and the
    search. While no picture has a star it is `disabled` (`--sunken`, `--faint`), with a `title` that says how
    ("Click ☆ on a picture to make it a favourite"). When the last star goes, every picture shows again.
  - In the tick bar: `.sbtn small` "★ Add to favourites"; when every ticked picture has a star already, it says
    "☆ Remove from favourites".
  - A star set in one place shows in the others at once, and after a redraw the focus stays on the star used. A
    star that could not be saved says why in the note line of the view where it was clicked ("The star was not
    saved: …"). The next saved star clears that line in both views and leaves any other note.
- **Tick bar with Compare**: the Photo tiles bottom bar (sticky) with the count ("3 pictures ticked"), up to 4 small
  previews (30px, `object-fit: cover`), `.sbtn small` "Untick all", `.sbtn small danger` with the trash icon
  "Delete…" / "Delete n…" (one `confirm`, then the Recycle Bin), and one `.pbtn small` "Compare n pictures" ("Compare"
  with fewer than 2). Compare works for 2 to 4; outside that it is `disabled`. It is always `aria-describedby` the
  hint line, which says why while it is grey ("Tick one more picture to compare." / "Compare shows up to 4 pictures:
  untick 1.") and what Delete does.
- **Compare view**: one grid `150px repeat(n, minmax(0, 1fr))`, gap `0 12px`; the first column is empty above the
  table and holds the row labels in it. Each picture column (`min-width: 0`, `container-type: inline-size`):
  - the picture as a button on `--sunken`, radius 10px, `object-fit: contain`, height `min(clamp(200px, 34vh,
    360px), 125cqi)` (never taller than 4:5 of its column, so 4 columns at 1100 px have no empty bands);
  - a caption line: the date and time short enough for 4 columns at 1100 px ("5 Dec 11:07", 11.5px `--mono`
    `--muted`, the file name as `title`) and at its right a 30px icon-only × "Take out of Compare" (it unticks the
    picture in the library too; the picture itself stays);
  - under it its own action, alone on its row so it has the whole column ("Use these settings"); a picture that
    cannot do it has no button (no grey one).
  - The head line above: the count ("3 pictures · up to 4") with `.sbtn small` "+ Add from the Gallery" (the
    library's own name) and "× Clear" at the right (Clear unticks only Compare's pictures); a `role="status"` note line
    ("Add one more picture from the Gallery to compare." with 1 left); an `.empty-state` with "Go to the Gallery".
- **Difference table**: a `dl` that spans all columns with `grid-template-columns: subgrid` (each row `display:
  contents`), so every cell lines up with its picture. Cells padding `7px 10px` (the `dt` without left padding), 13px,
  a 1px `--line` on top. The `dt` is the setting in `--muted`; a row that DIFFERS gets `--accent-soft` on its `dd`
  cells (not the `dt`) and a neutral `.tag.plain` "Differs"
  with the Lucide diff icon (`M12 3v14 M5 10h14 M5 21h14`) in its `dt` — never the status colours (different is not
  wrong) and never colour alone. A setting that is the SAME for all is written once (`grid-column: 2 / -1`) with
  "· the same for all" in `--faint`. A row no picture has is left out. A row that is no setting (the time it took) is
  never marked. With one picture left there are no marks and no "the same for all": plain values. Compare on the real
  value where the settings file has it, show the short one: two LoRA files with the same name in other folders differ,
  and then the cells show the full paths (LensLoom's JSON file has a folder for the first LoRA only). Long text (a
  prompt) wraps (`overflow-wrap: anywhere`).
- The picture window opened from Compare steps (← →) through Compare's pictures only; opened from the library, through
  the library as shown. When it closes, the focus goes to the picture seen last: Chrome itself puts the focus back
  on the button that opened a modal `dialog`, so the app's close code must not take that as a choice of its own.
- Check: the table cells line up with the picture columns (measure `left` of the `dd`s against the columns), no
  clipped buttons or names with 4 columns at 1100 px, no horizontal scroll at 1600 and 1100 px, light and dark; the
  star's `aria-pressed` and label follow in all three places, and the focus stays on it.
  Reference: LensLoom `web/app.html` (`.gl-*`, `.cm-*`, `.ph-star`, `#vwStar`, `renderCompare()`; page checks
  `gallery.js`, `compare.js`).

## Long job progress (agreed 2026-11-29, LensLoom Train; the user: "I see nothing", layout chosen after pictures)
- For a job of minutes to hours (a training): the `.prog` box (`--sunken`, radius 10px) with the bar and its Stop
  button, a text line with the step AND its percentage ("Step 210 of 1,500 (14%): training"), then a labelled list
  (`dl`, the app's fact-list style, never small mono lines): **Running for** (since this start), **Time left** with
  the clock time ("about 1 h 56 min, ready around 21:58"), **Speed**, the job's quality figure with a short
  explanation ("Loss 0.312 (it goes down slowly, with ups and downs)"), and **Next pictures** (what comes next, when).
- Before the first step: the `progress` has NO value (indeterminate, so no "0%" for a screen reader) and a block of
  `--accent` moves to and fro on the bar (`background` on the element, 1.8s, standing still under reduced motion),
  with **What happens** in one sentence and how long that usually takes.
- Variant **Load time** (agreed 2026-12-05, LensLoom Create and Edit picture; the user chose it from two designs side
  by side): when the app can know how long the same load took last time, the line under the bar adds it after the
  seconds so far, in the same mono line: "12 s so far · last time 1 min 12 s". A load right after a restart of the PC
  (cold: the files come from the disk, 3 to 4 times slower) keeps its own time and says so: "· after a PC restart:
  last time 2 min 50 s". The bar keeps its moving block and has NO value (never a share made from last time's
  number); the note is only text, so a screen reader hears no made-up percentage. No-break spaces inside the note,
  so a narrow box wraps the line at " · " only. No time yet: no note, the fixed sentence ("from a few seconds to a
  few minutes") stays. In a dialog footer state line, the seconds and the note go on a second line under the state
  text while it loads (side by side, 1100 px broke the state in two); the footer keeps its height. Status rows that
  say "Loading" use the same time. Reference: LensLoom `web/app.html` (`loadNote`, `loadHow`, `.pending.load-time`)
  and `server/loadtimes.py`.
- The list is not a live region (it changes every 2 s); the state tag above it is. The time left comes from the speed
  of the recent part of the job plus pauses still to come, never from the average since the start.
- While it runs, the side bar's session list shows one more line in every view: `--accent` label "Training:" plus
  the step and the time left; the view opens on its progress step when the user has not chosen another step.
- Check: loading and running states, light and dark, 1600 and 1100 px. Reference: LensLoom `web/app.html`
  (`#trnProg`, `#trnLive`, `#sideTrain`).

## Check box with its text (agreed 2026-11-29, LensLoom; GlyphGarage's `.dt-check`)
- An on/off option inside a form or an action bar (not a setting of the app: that is a `.toggle` switch). One
  `label.dt-check` holds the native checkbox and ONE `<span>` with the text: `display: inline-flex; align-items:
  center; gap: 8px; font-size: 13px`, the checkbox with `margin: 0` and `accent-color: var(--accent)`. Loose text
  nodes beside an inner `<span>` each get the gap, so wrap all text in that one span.
- The text says what happens, with an example in brackets when it helps ("Number the photos (mylora_01, mylora_02
  …)"); a `title` may add the detail. In GlyphGarage's forms it has `margin-top: 12px`; in a flex bar no margin.

## Shape buttons (agreed 2026-11-29, LensLoom Create; the user's idea, as Google Flow)
- Buttons that choose an aspect ratio show a small outline of that shape ABOVE the ratio: a 20px `svg` (24px
  viewBox) with one `rect`, `rx` 2, no fill, `stroke: currentColor`, width 1.75, its longest side 18 and centred,
  drawn from the ratio itself (one helper, such as LensLoom's `shapeIcon("16:9")`), never 10 loose pictures.
- The button is a column (`inline-flex`, `flex-direction: column`, gap 3px, padding `5px 10px`, min-height 50px);
  the selected one has the group's selected colours, so the outline follows the text. The icon is
  `aria-hidden="true"`: the button's name stays "16:9"; its `title` still says what the shape is for.
- Check: every outline has its button's real ratio (within 1 %), all buttons stay on one row at 1600 and 1100 px
  (LensLoom: 10 shapes), light and dark. Reference: LensLoom `web/app.html` (`#ratios`, `shapeIcon()`).
- **In a narrow side panel** (agreed 2026-12-05, PromptPrism Crop; the user chose "A: beside the text" after pictures
  of beside, above and a Shape menu at 1600 and 1100 px): when the ratios stand in a grid of 3 columns in an editor
  panel (about 330 px), the outline stands BESIDE the ratio (`inline-flex`, `align-items: center`, gap 6px) and the
  buttons keep the group's height, so the panel does not grow 80 px; the menu is not used there (the panel cut it off
  at 1100 px). Choices without a fixed ratio get their own outline from the same helper: Free a dashed square,
  Original the picture's own ratio, Custom a square with a plus. Reference: PromptPrism `web/app.html`
  (`#roiAspects`, `shapeIcon()`).
- **Shape menu** (agreed 2026-12-04, LensLoom Create; the user chose "A: menu" after a picture of a menu beside two
  rows of buttons, as Google Flow now does): with more than about 10 shapes, one button (36px, `--panel-2`, 1px
  `--line`, radius 10px, min-width 220px) shows the chosen shape: outline, ratio (600 13px), name (`--muted`) and a
  chevron that turns. It opens a menu under it like the ☰ menu (`--panel`, `--pop`, radius 12px, padding 6px, 360px,
  `max-width: calc(100vw - 32px)`) with two columns: wide shapes on the left, tall ones on the right, one pair per
  row, 1:1 at the bottom right. Each item: outline 22px beside the ratio (600 13px) over its name (12px); the chosen
  one has the accent colours. Names as Google Flow: 8:1 Wide banner, 4:1 Panoramic, 21:9 Cinematic, 16:9
  Widescreen, 3:2 Photo, 4:3 TV, 5:4 Print / 1:8 Skyscraper, 1:4 Tall banner, 9:16 Stories, 2:3 Poster, 3:4
  Portrait, 4:5 Social, 1:1 Profile. Opening puts the focus on the chosen item; a choice closes it and returns the
  focus to the button; Esc, a click outside or the focus leaving closes it; left/right go to the other column,
  up/down one row. A very thin outline (8:1) keeps its real ratio with a smaller corner (`rx` at most half the
  short side). Reference: LensLoom `web/app.html` (`.ratio-pick`, `#ratioBtn`, `#ratios`, `setRatioMenu()`).

## Form and result side by side (agreed 2026-12-01, LensLoom Create; the user chose "A: large picture" after three live examples)
- A page where you set things up and see the result: two cards in a grid `minmax(340px, 5fr) minmax(0, 7fr)`, gap
  16px, `align-items: start` (PromptPrism's `.ex-grid` proportions), both `max-width: none`. At 1180 px or less one
  column, the result right after the form. TensorTailor keeps its 3 columns; GlyphGarage's `.qr-grid` stays 1.15 / .85.
- The result card sticks while the form scrolls: `position: sticky; top: 0` (Chrome counts from inside the scroll
  area's padding, so 0 is the card's own place) and is never taller than the window: `max-height: calc(var(--content-h)
  - 2 * var(--content-pad-top))`, with `--content-h` set on `.content` by a ResizeObserver (its `clientHeight`). It is a
  flex column, so its list part scrolls inside it. Not sticky and no max height in one column.
- Folding blocks in the form: `details` with a 1px `--line` top border, the summary a flex row: the name 650 14px
  `--display` with ▸ / ▾ (`--faint`, 16px wide, as the folding table heads), and while closed a summary of its
  settings NOW on one line (13px `--muted`, ellipsis), hidden while open. One function fills every summary, called
  after every input in the card (one frame later, after the control's own handler) and after code that fills in
  settings. Open or closed is remembered per block in one localStorage key (`<prefix>-create-folds`), but only for
  the user's own clicks on a name (the summary's click marks the block; the later `toggle` saves it): a block the page
  opens (a focus moved into it, a note written into it, a search) opens without being remembered. Every code that
  moves the focus or writes a note into a block opens it first (`openFoldOf(el)`).
- Run row (PromptPrism's `#runDock`): the main button, its why-line and the progress in a block at the end of the form
  card, `position: sticky; bottom: calc(-1 * var(--content-pad-bottom))`, side margins of minus the card's padding,
  `--panel`, a `--line` top border; while it sticks (`.stuck`, checked on scroll once per frame and on size changes)
  a soft shade above it. A control with the keyboard focus behind it scrolls up until 8 px above it. The card's bottom
  padding becomes 12px. `.content` gets `--content-pad-bottom` (48px).
- View result (agreed 2026-12-05, PromptPrism full check VG-23, after a picture): in one column the result card lies
  below the form, out of sight after a run. The run row then gets a secondary button "View result" with a ↓ line icon,
  right after the main button. It shows only in one column, while there is a result and the result card's top lies
  below the top of the stuck run row (so it also shows while the card hides behind that row); a click scrolls the result card into view (smooth unless the user asked for reduced motion) and
  puts the focus on its heading (`tabindex="-1"`). Two columns: never shown.
- Check: no horizontal scroll and the result card inside the window at 1600 and 1100 px, light and dark, the run row
  stuck with long blocks and let go at the end, summaries right after a preset and after code fills in settings.
  Reference: LensLoom `web/app.html` (`.cr-split`, `details.fold`, `renderFolds()`, `#runDock`); page check
  `tools/page-checks/create-layout.js`.

## Style gallery (agreed 2026-12-12, PromptPrism Compose; the user chose "A: Stijl eerst" after two live designs with this pattern marked)
- For choosing ONE look from a set of about 15-40 that a picture shows better than a name (PromptPrism: picture
  styles). Above the cards a search box (`type="search"`, `.fld`, placeholder with examples) and a row of group chips
  (`.chips` with `.chip` buttons, `aria-pressed`, the first "All"); search and group work together.
- The cards in a scroll box (`max-height` about 420px, `overflow: auto`, `--sunken` behind them, radius 10px, padding
  8px; "Cards in a scroll box"): `display: grid; grid-template-columns: repeat(auto-fill, minmax(148px, 1fr)); gap:
  8px`. Each card is a `button` with `aria-pressed`: the picture on top (`aspect-ratio: 4 / 3`, `object-fit: cover`,
  radius 8px, `alt=""` because the name follows), then the name (600 13px) and a "good for" line (12px `--muted`).
  Card: `--panel`, radius 10px, padding 6px, `--elev`; hover a 3px `--accent-soft` ring; pressed = `--accent-soft`
  background with an inset 2px `--accent-ring` ring and the name in `--accent`; `:focus-visible` the 2px accent outline.
  In a contrast theme (forced colours) the cards get `border: 1px solid ButtonText` and the scroll box `1px solid
  CanvasText`, as their edge is a shadow or a fill there.
- Make the cards once and only show, hide and mark them afterwards (`hidden`, `aria-pressed`): rebuilding 25 cards
  with built-in pictures on every click parses and decodes them again.
- A click on the chosen card again chooses none. The label above the gallery says what is chosen ("Style · Watercolour"
  or "none chosen"). No match: one line in the box, "No style matches that search.", never an empty box.
- Pictures are built into the page (WebP, 320 × 240, at most 40 kB each) from a script in git that makes them all
  with the same subject and a shared seed (a style may get its own seed when the shared one gives a poor picture), so
  only the style differs; the build fails when a card has no picture or a picture
  made from older words. Their maker and licence go into THIRD-PARTY-NOTICES.md.
- Check: 1600 and 1100 px, light and dark, a search with no match, a group, the chosen card after a redraw. Reference:
  PromptPrism `web/app.html` (`#cmp-gallery`, `cmpRenderStyles()`).

## Type-or-pick row (agreed 2026-12-12, PromptPrism Compose Fine-tune; the user saw it marked in both designs and chose "A")
- For a value the user may type freely OR take from a list of good examples (a lens, a light, a mood). One row:
  `label | input | weight | pin` in a grid `minmax(96px, 9rem) minmax(0, 1fr) 64px 32px`, gap 8px, rows 6px apart;
  a group of rows may get a small heading (600 12px `--faint`, upper case, 0.04em spacing).
- The input is a `.fld` with `list=` and its own `datalist` of options (GlyphGarage's city box is the precedent),
  `autocomplete="off"`, placeholder "Type, or pick from the list". Chrome shows only the options that match the text,
  so on focus the box keeps its text aside, shows it greyed as the placeholder and empties itself: a click or Down then
  shows every option. Leaving the box without a choice puts the text back (Tab through the rows never wipes them); Esc
  puts it back and keeps the focus, so the user can edit it; Backspace or Delete in the emptied box drops the kept text
  (the row is then empty when the focus leaves). Emptying from code fires no input event, so the result stays.
- The weight is a `number` box (min 0.4, max 2, step 0.1, placeholder "1.0", `aria-label` "Weight of <row>",
  `title` naming the engines that use it); a typed value outside the range is clamped when the box is left. The pin is
  a 32px icon button with `aria-pressed` ("Keep <row> on Surprise me"); pressed = accent colours, and in a contrast
  theme `border: 1px solid ButtonText`. An app that needs no weight or pin leaves that column out.
- A result built from these rows (a prompt) is changed in place, not rebuilt: leaving a box renders again, and a
  button rebuilt under the mouse loses the click that left the box.
- Check: Tab through filled rows keeps every value, Esc and Backspace as above, the list opens with every option, a
  weight of 5 becomes 2, light and dark at 1600 and 1100 px. Reference: PromptPrism `web/app.html` (`.cmp-row`,
  `cmpListBox()`), GlyphGarage `web/app.html` (`tz.listBox()`).

## Score bars (agreed 2026-12-12, PromptPrism Optimise; the user chose "A: Tabs" with this pattern marked in all three designs)
- For one score made of a few named parts (PromptPrism: a prompt scored on six parts), each with a short reason. A
  grid `118px minmax(0, 1fr)`, gap 18px: on the left the total in a box (`--sunken`, inset 1px `--line`, radius 12px,
  centred: the number 700 34px `--display`, under it "of 100" 12px `--mono` `--faint`, then one word 600 12.5px
  `--text-2`); on the right a `ul` of parts.
- One part per `li`: a grid `136px minmax(0, 1fr) 40px` (name 600 13px | bar | number 12.5px `--mono`, right-aligned),
  then the reason on its own line across all columns (12.5px `--muted`); a 1px `--line` between parts. The bar is 8px
  high, radius 99px, `--sunken` with an inset 1px `--line`; its fill is `--accent` with the part's share as its width.
- The fill is ALWAYS `--accent`, never a status colour: a low score is not a fault of the app. The bar has
  `role="img"` and `aria-label="64 of 100"`, so the number is never told by colour or length alone. The word beside
  the total is made by the page from the number (fixed bands, written in Help), never taken from an AI.
- A part with no score (an AI that gave none) shows no bar and no number, but the app's "no answer" block in its place;
  never an invented or default number.
- In a contrast theme (forced colours) the bar gets `border: 1px solid CanvasText` and its fill `background: Highlight`
  (`forced-color-adjust: none` on the fill only).
- Check: light and dark at 1600 and 1100 px, a score of 0 and of 100, a missing part. Reference: PromptPrism
  `web/app.html` (`.op-bars`), design `design\optimise-2026-12-12\`.
- `check_house_style.py` warns (since 2026-12-12, observe mode) on a fill `.bar i` in a status colour, missing contrast-theme
  rules for the bar and its fill, and a `class="bar"` without `role="img"` and an `aria-label`. The look itself (sizes, grid) is
  checked by the app's own page test.

## Paste-back box (agreed 2026-12-12, PromptPrism "Online chat"; the user chose "B: Engine in Settings" on a page with three labelled designs)
- For an app that asks an online chat (Gemini, ChatGPT, Claude in the browser) WITHOUT an API key: the app copies
  the whole question, the user sends it there and pastes the chat's answer back. The online way is one more engine in
  Settings ("Online chat"), never a second Run button; with it chosen, Run reads "Copy the question" and the run waits.
- The box goes in the result card: under its heading while the card is empty (the empty state is hidden, not
  removed), at the card's top, full width and 16px above the result when a result is there (never inside a head row
  beside its buttons). It is
  a `div` with `role="group"` and `aria-labelledby` its `h3` "Waiting for the chat's answer" (15px), one hint line
  that names the subject and "Engine: Online chat (change it in Settings)", then two numbered steps.
- The steps are the "Steps" boxes (`--panel-2`, `--elev`, radius 10px, padding `10px 12px 10px 42px`, the number in
  a 20px accent circle), but in ONE column (`grid-template-columns: minmax(0, 1fr)`, gap 10px), as step 2 holds a
  text box. Step 1 "Ask the chat": a sentence and small buttons "Copy the question again" and, when a picture goes
  with it, "Copy the picture" (PNG on the clipboard) and "Save the picture" (the picture the app sent, not the
  original). With several pictures (agreed 2026-12-12, PromptPrism Refine), one "Copy picture 1", "Copy picture 2", …
  per picture and one "Save the pictures" (one file each, numbered); the sentence says "add the N pictures in order,
  picture 1 first" and the question itself says the pictures are attached in order. Step 2 "Paste its answer here": a `textarea.fld` (min 110px high, 12.5px `--mono`, `resize: vertical`,
  a `sr-only` label, `spellcheck="false"`), then one main button "Read the answer"; Ctrl + Enter in the box does the
  same and never starts a new run.
- A refused paste keeps the box and the text and shows the reason under it (`role="alert"`, `aria-invalid` and
  `aria-describedby` on the box): empty, too long (a set limit), the app's own question pasted back (the question
  carries a fixed mark line), or no JSON object in it. Never a silent nothing. A copy the browser refuses (a page
  that lost the focus) is said in the box too (`role="alert"`), with "Copy the question again" as the way out; the box
  first, then the copy, so a fallback copy puts the focus back in the answer box.
- Ctrl + Enter anywhere in the box (the answer box or one of its buttons) reads the answer; it never reaches the
  page's own Ctrl + Enter run. A redraw of the card while the answer box has the keyboard keeps the keyboard and the
  cursor there (read that BEFORE the redraw); after the answer is read the focus goes to the result's heading.
- The wait works like a local run: the busy state stays on, Stop ends it, a newer question replaces the older one,
  and the answer goes through the same reading and repair as a local model's. The result names its source
  ("Online chat (pasted)"). A tool that cannot wait for a paste (a quick one-off ask) refuses this engine with a
  clear sentence. The box and the text survive a redraw of the card; the keyboard focus stays in the box.
- In a contrast theme (forced colours) each step box gets `border: 1px solid CanvasText`.
- Help gets a row for the engine and one per button. README names what leaves the PC: only what the user pastes.
- Check: light and dark at 1600 and 1100 px, every refusal reason, Stop while waiting, a redraw while waiting, the
  picture buttons. Reference: PromptPrism `web/app.html` (`.chat-wait`, `chatAsk()`, `chatRead()`), test
  `tools/make-test-chat.mjs`, design `design\chat-2026-12-12\` (gitignored).
- `check_house_style.py` warns (since 2026-12-12, observe mode) on a box with class `chat-wait` without `role="group"`
  and `aria-labelledby`, and on a page with such a box but no contrast-theme border for `.chat-steps` boxes. The text
  box's label and the refusals are checked by the app's own page test.

## Version tabs row (agreed 2026-12-12, PromptPrism Refine; the user chose "A: Form + version tabs" on a page with three labelled designs)
- For results made one after another from the same thing, where every one stays (PromptPrism: each refinement round
  is a version). It sits at the top of the result card of "Form and result side by side".
- One row (flex, gap 8px, `align-items: center`): the house-style `.tabs` row (`role="tablist"` with
  `aria-label="Versions"`, `flex: 1; min-width: 0`), then a small secondary button "Copy as new version" (no AI: the
  same result as a new tab, to go on from it another way) and a 32px icon button with the bin icon whose
  `aria-label` and `title` name the version ("Delete version 3"). The two buttons never shrink (`flex: none`).
- Tabs read "Version 1", "Version 2", …; a number is never used twice, also after a delete. The newest tab is chosen
  after a run, and the keyboard focus goes to it when the run was started from the run button or Stop. The arrow keys
  move between tabs (as every tab row); with more tabs than fit, the row scrolls sideways inside the card (the
  house-style tab row), never the page.
- Delete has no question: a note bar "Deleted version 3." with an "Undo" button takes its place at the top of the card
  and gets the focus; Undo puts the version back at its place and focuses its tab. Starting again (Reset) with
  versions that are not saved asks first with a question bar ("Keep the versions" / "Start again"; Esc keeps).
- Under the row: the version's own title (16px `--display`), one source line (engine, model, time, where it came
  from: "from your prompt" or "from version 2"), the input it was made from in a `--sunken` box, the result block
  with its buttons, then a second, small tab row ("About this version" / "Changes word by word") with its own name.
- Save keeps the whole set as ONE History entry; a test answer is never saved.
- Check: 12 versions at 1100 px dark (no sideways page scroll, the buttons stay inside the card), delete + Undo,
  the focus after a run, a contrast theme. Reference: PromptPrism `.rf-vhead`, `rfRenderResultCard()`, test
  `tools/make-test-refine.mjs`, design `design\refine-2026-12-12\` (gitignored).
- `check_house_style.py` warns (since 2026-12-12, observe mode) on a `role="tablist"` without `aria-label` or
  `aria-labelledby` (every tab row, not only this one).

## Rolled choices and a Make list (agreed 2026-12-13, PromptPrism Compose I7; the user chose "I7 A" on a page with three labelled designs)
- For a text with choices in it (`a {red|blue|gold} dress`): the result shows ONE rolled text, and a list makes many.
  The form keeps the text as typed; everything that leaves the page (Copy, Send, Save, counts, checks) gets the rolled
  text, never the braces. Only a group with a `|` counts; other brace syntaxes pass unchanged.
- In the shown result each rolled word is a `<mark class="cmp-pick">` (`--accent-soft` background, `--accent` text,
  weight 600, radius 4px, padding 0 3px; a 1px `CanvasText` border in a contrast theme). The marks are made only for
  the screen copy; the copied text has none, and the shown text reads exactly as the copied one (same capitals, spaces
  and dots: test it on every tab).
- Under the result's buttons a "Roll again" secondary button (hidden without groups; it always changes at least one
  word) and an info note "Choices: 2 groups in your text · 6 combinations. …". Under the note a small secondary button
  "List all 6 prompts" (at most 12) or "Make 12 prompts" (more; 12 different ones at random, hint "12 of 48, picked at
  random; click again for others").
- The list: an `<ol class="cmp-make">` in a 1px `--line` box (radius 10px, `--panel`), rows of a grid `24px minmax(0,
  1fr) auto` (number in `--muted` 12px tabular, the text 13px clamped to two lines with the whole text as `title`, a
  Copy button), then "Copy all N" (one item per line). The list follows the tab or mode on screen, leaves out items
  that would be empty, and goes when the choices change or on Reset; its Copy buttons check that it still fits.
- A seam for tests: the random source is one object (`CMP_RAND.next`) a test can replace.
- Reference: PromptPrism `cmpChoiceSpans`, `cmpRollText`, `cmpRenderChoices`, test `tools/make-test-compose.mjs` (I7
  steps), design `research\design\2026-12-13-I7-I9-design.html` (gitignored).

## Opinion marks and shorter versions (agreed 2026-12-13, PromptPrism Optimise I9; the user chose "I9 A" on the same page)
- For an AI's judgement on words of the user's own text (weak or filler words): a tab of its own in the report's tab
  row ("Shorter"), never mixed into another tab.
- "Your prompt, marked": the text as the user wrote it, each named word in a `<mark class="op-weak">` with no
  background and a wavy underline (`text-decoration: underline wavy var(--marginal)`, 1.5px, offset 3px; `CanvasText`
  in a contrast theme) plus a hidden " (weak)" for screen readers, so colour is never the only sign. A count "7 marks"
  in the block head. Only words the text holds as written are marked (whole words, any capitals, a space matches any
  run of spaces, a CJK neighbour never blocks a mark, accents stay with their letter, overlapping marks merge into
  one); the others are listed under it ("Named, but not in your prompt as
  written: …").
- The hint under it always says WHOSE opinion it is ("in the opinion of the model in LM Studio / the online chat's AI /
  the Test answer (no AI); not a fixed rule"), and says so plainly when nothing could be marked or nothing was named.
- Then one result block per shorter version ("About 75%", "About 50%"): the house-style block head with "23 of 29
  words" (tags and CJK characters count one by one) and Copy, the text, the length note, and "Use as my prompt" (puts
  it in the form's box and focuses it). A missing part shows the house-style missing block with "Ask for this part
  again"; an empty list of words is an answer, not a missing part.
- Reference: PromptPrism `opShorterHtml`, `opWeakMarks`, test `tools/make-test-optimise.mjs` (I9 steps).

## Large picture with small pictures (agreed 2026-12-01, LensLoom Create Pictures card)
- For pictures made one after another (a session's results): ONE picture large, the newest, or the one chosen below
  it, as a button (`zoom-in` cursor, `--sunken`, radius 10px, `object-fit: contain`, about 60vh tall, at least 220px)
  that opens the picture window; under it its facts on one line (12.5px `--muted`, the seed in `--mono` 600) and its
  actions in one row (`.res-acts`: the main one filled, then secondary, the bin as an icon-only button at the end).
- Then ALL pictures, newest first, as small buttons in `repeat(auto-fill, minmax(84px, 1fr))`, gap 8px,
  `aspect-ratio: 4 / 5` and `object-fit: cover` on the `img` (on the button, the rows of a scrolling grid come out too
  low), `loading="lazy"`, each with `aria-pressed`; the one shown large has a 2px `--accent` outline. A click shows it
  large and keeps the focus; a redraw keeps the focus on the same picture's new button.
- A new picture always shows large at once; a chosen one stays through redraws; after a delete the next one shows
  (the one before at the end); after the picture window closes, the picture seen last there is the large one.
  Nothing yet: an `.empty-state` box that says what will be there.
- Check: in the result card of "Form and result side by side"; with 14+ pictures the small ones scroll inside the card.
  Reference: LensLoom `web/app.html` (`#resShow`, `#resThumbs`, `renderBig()`); page check `create-layout.js`.
- Live preview (agreed 2026-12-01, LensLoom S3; the user chose it after a picture): while a picture is being made, the
  large place shows a quick preview (refreshed as the job goes) with an opaque status label at its top left
  (`.tag.info.live-tag`: `--panel` background, `--accent` text, `--elev` shadow, a filled dot, "Live preview · step N of
  M"); its facts line says "Picture i of n · step N of M · a quick preview: the finished picture replaces it"; the
  actions row is hidden and the large button is disabled but at full strength (`opacity: 1`): nothing is saved yet.
  The first small picture is a "Live" tile (the same label, 11px, at its bottom left). A chosen older picture stays
  large; the Live tile, or a new job, follows the job again. The finished picture replaces the preview.

## Picture window (one picture large in a dialog; LensLoom viewer 2026-11-29, written down 2026-12-05 for BootBay's app pictures, the user chose "with ← →" after pictures)
- A modal `dialog.dlg.viewer`, `width: min(1500px, 96vw)`, `height: 92vh`: the house `.dlg-head` (the `h2` says what
  is shown, "GlyphGarage: the main page"), at its right ← and → as 30px `.dlg-x` buttons ("Previous picture (←)",
  "Next picture (→)") and the × "Close (Esc)". The stage fills the rest on `--sunken`; the `img` sits at `inset: 14px`
  with `object-fit: contain` (the whole picture, as large as fits), with a real `alt`.
- The arrow keys step too (not while typing), through the list the window was opened from, in its order; no wrap:
  ← is `disabled` on the first picture and → on the last. On opening the focus goes to → (← when → is grey, else ×);
  a step that greys the button just used keeps the focus in the window the same way. A click on the backdrop closes.
  When it closes, the focus goes to the button of the picture seen last (the app code moves it there; Chrome's own
  return goes to the opener).
- What goes beside or under the picture depends on the app: LensLoom has a 340px side column with the picture's
  settings and its actions; BootBay has a foot line (`--line` on top, 12.5px `--muted`) with the facts of the picture
  ("Picture of version v2026.12.05, made on 2026-12-05 in an empty browser") and at its right the same action as the
  card (`.sbtn small` "Open <App>", grey with the same reason as the card's button).
- An app with favourites puts the star in the head before ← → (see Picture library: Favourites in a library).
- Check: opens from the button and with Enter, ← → and the arrow keys step, Esc and × close, the focus comes back,
  no scroll bar in the stage at 1600 and 1100 px, light and dark. Reference: LensLoom `web/app.html` (`#dlgView`),
  BootBay `src/start.template.html` (`#dlgShot`).

## Row picture (a picture at the start of a list row; agreed 2026-12-11, BootBay ISO rows, the user chose "A" after pictures, then approved the built 2 TB page)
- For a list where each row is one thing that has a screen (BootBay: what an ISO shows after the start): a
  `button.iso-shot` as the row's lead, 136px wide, `aspect-ratio: 16 / 10`, `border-radius: 6px`, the picture as
  `background: var(--sunken) center / cover`, a 1px `--line` ring (`box-shadow`), `cursor: zoom-in`; hover adds a 3px
  `--accent-soft` ring, `:focus-visible` the 2px `--accent` outline. Its `title` and `aria-label` say what opens
  ("Show the screen of <title> large").
- The whole group gets the wide lead (`.item.wide-lead`, `--lead: 136px`) only when at least one row in it has a
  picture; a row without one then shows its normal icon centred in the same 136px 16:10 tile, so the texts line up.
  A group with no pictures keeps the normal small icon.
- A row without a picture says why in its text (`p.why`, "No picture: <reason>"), never an empty tile alone.
- A click (or Enter) opens the Picture window (above), stepping with ← → through the pictures of the same group in
  page order; the foot line gives the facts ("Picture of version 26.7, made on 2026-12-11 in a test VM (QEMU, UEFI
  start, no network)"; no version: "Picture made on ...") and at its right the row's own action (Test), grey for the
  same reason.
- Pictures are built into the page as WebP (16:10, never cropped: black bars), at most 150 kB each.
- Check: thumbnails in dark and light at 1600 and 1100 px, a group with and without pictures, the window, ← → and Esc
  (focus back on the picture seen last). Reference: BootBay `src/start.template.html` (`.iso-shot`, `wide-lead`,
  `#dlgShot`).

## Status button in the top bar (agreed 2026-12-01, LensLoom; extends GlyphGarage's Offline / Online pill)
- A state that matters all the time, with more facts behind it (LensLoom: the engine; the facts were a whole card): a
  `button.pill` at the start of `.top-actions` with a 14px icon and the state in words ("Engine on · model loaded"),
  `aria-haspopup="dialog"`, opening a `dialog.dlg` with the facts (a status list) and a Refresh button in its head.
- Colours follow the status label kinds (rule 3), the same `MARK` icons: good = `--perfect` on `--perfect-soft` with a
  1px inset ring, information = `--good`, fault = `--tight`; a resting state (off) is the neutral grey pill with its
  own line icon (LensLoom: the power icon of Start engine). The words always say the state.
- Reference: LensLoom `web/app.html` (`#btnStatus`, `renderPill()`, `#dlgStatus`).

## Settings check (agreed 2026-12-01, LensLoom Create "Check my settings"; the user chose the place after two pictures)
- Tips about the form's own settings, each with a button that makes the change and an Undo after it. No sister app
  had this; it builds on LensLoom's Suggestion box (Improve prompt).
- A secondary button (`.sbtn`, check-box line icon) beside the main button in the Run row, `aria-controls` the box and
  `aria-expanded`. The box opens RIGHT ABOVE the Run row (the user's choice over "under the presets"): the Suggestion
  box look (`.ai-box`: `--panel-2`, `--elev`, radius 10px; the head with an `h3`, a `--muted` count line "4 tips · 1
  changed" and the cross), then one row per tip (`--panel`, 1px inset `--line`, radius 8px, padding `10px 12px`, gap
  8px): a status label (rule 3) plus a 13.5px 600 title, a 13px `--muted` reason that also says what the button will
  do ("Apply puts it at the start: …"), and the buttons in one row (all `.sbtn small`: the main button of the page
  stays the only filled one). A muted hint line at the end says where the rules come from.
- Kinds: "Change" = warning label (a setting we advise to change); "Good to know" = information label (a choice, or a
  note without a measured fix: then no button); after a click "Changed" = good label with the old and the new value
  and an Undo (Undo line icon). With nothing left: one row "Nothing to change" (good label).
- A button changes the field through its own `input` and `change` events, so every summary and check follows. Undo
  puts the old value back only while the field still holds what the button put there; otherwise that row drops its
  Undo. A text the page already has an Undo for (a prompt) also goes on that Undo, never a second history.
- While open the tips follow every change (redraw only when the rows change, so the focus stays). Opening scrolls the
  box above the sticky Run row and focuses its first button; a button moves the focus to its Undo and Undo back to
  the button; the cross, `Esc` or a second click on the opening button closes it (the Undo buttons go) and the focus
  goes back to the opening button. No redraw while a pointer is down in the box (a field that loses the focus may
  change, and a redraw between press and release loses the click); the release redraws.
- A text change with no clean place (LensLoom: a word glued to the trigger word, "katmoco26's") gets no button: the
  tip says what to write.
- Check: light and dark at 1600 and 1100 px, the box fully above the stuck Run row after opening. Reference: LensLoom
  `web/app.html` (`#btnCheck`, `#ckBox`, `checkTips()`, `renderCheck()`); page check `tools/page-checks/create-check.js`.
- Variant "Picture review" (agreed 2026-12-02, LensLoom "Review this picture"; the user chose "B: above Generate"
  after two pictures): tips about one RESULT, from an AI, in the same box and rows. The opening button (`.sbtn small`,
  eye line icon) sits in the result's action row (beside Open large), not in the Run row; the box opens right above
  the Run row too, below the Settings check box when both are open. The head's count line names the model and the
  seconds ("vision-12b · 4.2 s · 3 to change"), a muted line under it gives the AI's one-sentence summary, and a
  waiting line counts the seconds while the AI works (the opening button is grey until the answer is in; closing the
  box drops a late answer).
- Its first button puts the result's own settings in the form (as "Use these settings"), then makes its change; one
  snapshot per review. Each change has its Undo; the last Undo puts the form back as it was before the first button,
  including the text's own Undo list. A change by hand to ANY field (also the text's own Undo) drops the Undo rows and
  the snapshot, so a last Undo never overwrites it. Two buttons for one field: the second takes over the first one's
  Undo (back to the result's value). While the AI works, the focus waits on the box's cross (the grey opening button
  cannot hold it) and the main button of the Run row waits when both would use the same hardware (LensLoom: the GPU).
- A check the AI does unreliably (LensLoom: hands) is always "Good to know" without a button, and says to check it
  yourself. The checks that are fine go in one "Good" row at the end (unsure ones with the AI's reason).
- The focus moves to the first button only when it was still on the opening button or in the box; when the action row
  is hidden at close, it goes to the first visible button of the Run row. Reference: LensLoom `web/app.html`
  (`#resReview`, `#rvBox`, `reviewTips()`, `renderReview()`); page check `tools/page-checks/create-review.js`.
- Variant "Ask the AI" (agreed 2026-12-02, LensLoom; the user chose "B: own button" over "inside the Settings check
  box" after one side-by-side picture): AI advice about the form's settings FOR A GOAL the user writes. Its own
  secondary button (`.sbtn`, the sparkle icon of the AI helper) right after the Settings check button in the Run row,
  `aria-controls` + `aria-expanded`; its own box right above the Run row, below the other two boxes, so the rule box
  stays "no AI". Under the head a label ("What do you want to change?"), then the field and a small main button
  ("Ask", `.pbtn small` as high as the field) in one `.sel-row`, then a muted hint with examples; Enter asks. Opening
  focuses the field. The answer: the AI's summary as a muted line, then one "Change" row per piece of advice (title
  "Steps 20 → 28", from the settings as they were when asked; reason "The AI says: “…”"; one `.sbtn small` button),
  a "Good to know" row that counts the advice the app left out (against its measured rules, or no change), or one
  "Nothing to change" row. Buttons and Undo work as in the Settings check (shared code); a text the button adds is
  made at the click from the field as it is then. A muted note at the end says what went to the AI. Waiting, focus on
  the cross while busy, a late answer after closing, and the Run row's main button waiting: as in "Picture review".
  The goal text stays when the box closes. Reference: LensLoom `web/app.html` (`#btnAsk`, `#adBox`, `adviceTips()`,
  `renderAdvice()`); page check `tools/page-checks/create-advice.js`.
- Variant "Tool tips" (agreed 2026-12-02, PromptPrism Picture editor; the user chose "B: in each tool" over "A: all
  tips in the overview tool" after two pictures): measured tips about ONE PICTURE in an editor with a tool rail and
  one Apply per tool. Each tool panel shows its own tips at the top, right under the panel's intro, in the same box
  and rows (head `h3` "Tips for this picture", count line, cross); no opening button, because the panel is the form.
  No tips: no box. The cross hides the box for this picture only. A button sets that tool's own controls the way a
  hand change does (its settings, then the normal redraw), so the "not applied yet" dot, the preview and the tool's
  Apply follow; the focus goes to its Undo. A tip shows only while its controls still hold their start values (you
  have not touched them yet); a "Changed" row keeps its Undo while the controls hold what the button put there.
  NEVER a button in one tool that changes another tool's controls: the Apply on screen would not include it. The
  overview tool (PromptPrism: Prepare for AI) keeps its own steps and adds one line "Tips in other tools" with one
  `.sbtn small` per tool ("Detail · 1 tip") that opens that tool, shows its box again and focuses its first button.
  Taste ("dark on purpose?", a warm sunset) is "Good to know"; only a clear fault is "Change". The measurements run
  once per picture in use, in the same pass as the overview's checks. Reference: PromptPrism `web/app.html`
  (`toolTips()`, `renderToolTips()`, `.tt-box`).
- Variant "AI advice in tools" (agreed 2026-12-02, PromptPrism Picture editor; the user chose "A: own box" over "B:
  AI rows inside the tips box" after two pictures): AI advice about ONE PICTURE in an editor that has "Tool tips". The
  shape of "Picture review": a fixed checklist, no goal field. The overview tool gets a section "Ask the AI" (a `vrow`
  label, a muted hint, one `.sbtn small` with the sparkle icon of the AI helper): one vision call for the whole
  picture. The answer box `.ai-box` "AI advice" in the overview: the count line names the model, the seconds and the
  tips ("gemma-4-12b · 14 s · 3 tips"), a muted line with the AI's one-sentence summary, one `.sbtn small` per tool
  with advice ("Light & colour · 2") that opens that tool as "Tips in other tools" does, and a muted note. Each tool
  shows its rows in its OWN box "AI advice" right under "Tips for this picture" (same rows, count line "model · 2
  tips", a cross), so the measured box keeps its "No AI" note; the muted note of the AI box says what went to the AI.
- The AI says WHAT and WHY; the app makes the number from its own measurement and clamps it to the control's range.
  The reason starts "The AI says: “…”", then what was measured and what the button sets. When the measurement does not
  back the advice (AI: too dark; measured: normal), a "Good to know" row without a button says so. When the AI calls a
  measured fault "on purpose" (evening light), a "Good to know" row without a button points to the measured tip, which
  stays. Buttons, Undo and "only while the controls hold their start values" are shared with Tool tips. Waiting line
  with the seconds, the opening button grey while busy, the focus on the box's cross, a late answer dropped after
  closing or after a new picture; the page's main action that uses the same AI (Run) waits. One voice for screen
  readers (release review 2026-12-04): the waiting line, the count line and the error line are NOT live regions (a
  live waiting line reads its seconds every second, and a live count or error line repeats the announcement); the
  page's own announcer (an off-screen `aria-live="polite"` region in the page frame, PromptPrism `#srLive`) says the
  start once and the result or the error once. The answer moves the focus from the box's cross to its first tool
  button, but not while the editor is locked (an Apply at work): then the opening button stays grey too. Reference:
  PromptPrism
  `web/app.html` (`aaTips()`, `renderAiAdvice()`, `askAiAdvice()`, `#aaBox`).
- Folding tips in a narrow window (agreed 2026-12-04, PromptPrism Picture editor; the user chose it after a picture
  at 1100 px, because the tips and the AI advice pushed the tool's own controls out of view): at the editor's narrow
  width (the same media query that moves its history under the panel; PromptPrism: `max-width: 1280px`) every tool's
  "Tips for this picture" and "AI advice" box starts folded: only its head row, with the count line and the cross,
  so the controls stay in view. A variant of "Folding blocks", but NOT a `details`: the cross must stay visible and
  clickable while folded, and a button inside a `summary` is not allowed. The `h3` holds one toggle button (no
  frame, the head's font) with ▸ / ▾ (`--faint`, 16px wide) before the name, `aria-expanded` and `aria-controls` (the
  rows and the note); a class on the box hides the rows and the note (never `hidden`: that stays the cross's state).
  The box's bottom padding equals its top padding while folded. A click on the name opens or folds it and is
  remembered per box (`tt-light`, `aa-document`, …) in one localStorage key (`<prefix>-tip-folds`, try/catch), but
  only the user's own clicks: code that opens a box (the overview's "Tips in other tools" and AI buttons, a focus
  moved into the box) opens it without remembering. Every code that moves the focus into a box opens it first. Above
  the narrow width every box is open and the toggle is inert (no ▸, not a button in the tab order); crossing the
  width (a `matchMedia` change) redraws. Contrast themes: the toggle gets the normal focus outline. Reference:
  PromptPrism `web/app.html` (`ttFold`, `ttFoldNow()`).
- Folding cards (agreed 2026-12-10, BootBay 24, Start page "USB stick check" and "Sync with Umbrel"; the user gave
  the OK after seeing it): a big card on a busy page that the user may fold away at any width. Its `h2` holds one
  toggle button `.fold-btn` (no frame, `font: inherit`, the card title's look) with a mark `.fold-mark` before the
  name (`--muted`, 15px, 18px wide; ▾ open, ▸ folded, drawn by CSS from `aria-expanded`), plus `aria-expanded` and
  `aria-controls` (the card's body). NOT a `details`: the card head keeps its icon, its small line and its end
  slot (buttons such as "Check now" stay clickable while folded). Folded = a class `folded` on the card that hides
  every `.fold-body` and drops the head's bottom line; never `hidden`. Every card starts open; the user's own
  clicks are remembered per card (`data-fold="usb"`, …) in one localStorage key (`<prefix>-card-folds`, a list of
  folded keys, try/catch). Focus ring: 2px `--accent`, offset 3px. Use it only for a card a user returns to now and
  then, never for the main content of a view. Reference: BootBay `src/start.template.html` (`.fold-btn`,
  `[data-fold]`, `setFold()`, `bb-card-folds`).

## Name parts (agreed 2026-12-02, TensorTailor Help "Reading a model file name"; the user chose it after pictures)
- Explains a code or name made of parts (a file name, a version string): one panel `.nameparts` (`--panel-2` +
  `--elev`, radius 12px, padding `16px 18px 18px`, like a chart panel). At the top the example in `500 18px
  var(--mono)`, each part with a 2px `--accent` underline (`inset 0 -2px 0`) and an 18px `--accent` number circle
  centred above it; the separators (`-`, `.`) in `--faint`. One accent colour for all parts, never one colour per
  part (amber and green already mean warning and OK).
- Under it a grid of part cards `repeat(3, minmax(0, 1fr))`, gap 10px: `--panel` + `--elev`, radius 10px, padding
  `9px 12px 10px 40px`, the number in a 20px `--accent` circle at `left: 12px; top: 10px` (as Steps), the part in
  `600 13px var(--mono)` `--accent`, then a bold short name and one muted 12.5px sentence. Number text in
  `--accent-text` (white text on the light dark-mode accent is too faint).
- Optional: a small to-scale bar row for what the parts change (TensorTailor: F16 54 GB vs Q4_K_M 16.4 GB), and one
  muted note with the limits ("read from the name only"). The name line is `aria-hidden`; a `.sr-only` line reads
  the whole example, and the cards carry the meaning. A Help search hides the panel when its text does not match.
- Per item in a list (TensorTailor Files): a `button.q` "?" after the name toggles a full-width row under it (`td
  colspan`, spanning the grid in a narrow panel) with a soft `--accent-soft` box: a `dl` of part (mono, `--accent`)
  and meaning (muted), one "read from the name only" line, and a link to the Help part. The open state survives a
  redraw; `aria-expanded` on the button. Reference: TensorTailor `web/app.html` (`.nameparts`, `nameParts()`,
  `partsRow()`, `toggleParts()`); test `tools/test-filename-parts.json`.

## Commands, setup warnings and results from sister apps (agreed 2026-12-04, BootBay; the user chose all three after pictures)
Built from parts the sister apps already have: TensorTailor's command line `.cmd` (code + Copy) and `.warn-box`,
GlyphGarage's and PromptPrism's `.copy` button (with its copy icon) and GlyphGarage's self-copying `.kb` chips.
- Command panel (a button that runs a command; BootBay PowerShell tools): beside the row's main button a `.sbtn small`
  "Command" (code line icon `<>`), `aria-expanded` and `aria-controls`. It toggles a panel under the row that spans the
  whole row (`grid-column: 1 / -1`): `--panel` with a 1px inset `--line`, radius 10px, padding `12px 14px`. Inside: a
  13px `--text-2` label that says what the command does and whether it changes anything (taken from the item, never a
  fixed "read-only"); the command line as TensorTailor's `.cmd` (flex, gap 8px, padding `8px 8px 8px 10px`, radius 9px,
  `--sunken` + 1px inset `--line`; the code `12.5px var(--mono)`, a little larger than TensorTailor's 12px so it reads
  as the chips, `white-space: pre-wrap; overflow-wrap: anywhere`, so a long path wraps and never scrolls the page;
  `check_house_style.py` warns when a `.cmd code` rule does not wrap) with a `.copy` button at its end; then the
  secondary buttons in one row (`.sbtn small`, for example "Open script"); then a label "Main commands inside the script:" and the chips, each a
  `button.kb` (`12.5px var(--mono)`, `--sunken`, 1px `--line`, radius 6px, padding `1px 7px`; hover `--accent-soft`,
  `--accent-ring`, `--accent`) that copies itself, `aria-label` "Copy command: …". The shown command is exactly what the
  button runs (same arguments, same order; a test compares them), and every chip is a literal piece of the script (a
  test checks it). Search words that are not commands (BootBay: `ipconfig` for Network) only feed the search.
- The open state survives a redraw (a `Set` of open ids that the render reads), as Name parts' per-item toggle does
  (TensorTailor `toggleParts()`); a second click, or `Esc` inside the panel, closes it and puts the focus back on the
  Command button. Copy has the textarea + `execCommand` fallback (TensorTailor) and confirms with the toast. A button
  that needs a helper or a file that is not there is grey with a why line (`aria-describedby`, rule "Empty states").
  Contrast themes: the panel, the command line and the chips get a 1px `CanvasText` border. While its panel is open
  the Command button looks pressed: `.sbtn[aria-expanded="true"]` gets `--accent-soft`, `--accent` text and an inset
  1px `--accent-ring` (agreed 2026-12-04, BootBay GUI review; every toggle button with `aria-expanded` does the same).
- Setup warning with buttons (something the page needs is missing on this PC; BootBay: QEMU): one block at the top of the
  view, TensorTailor's `.warn-box` fill and edge (`--marginal-soft`, 1px inset ring of `--marginal` at 26%, radius
  10px), with block room: padding `14px 18px` (TensorTailor's one-line boxes: `8px 10px`). Not the Internet switch's
  note with a 3px left edge: that one shows a lasting state, this one asks for an action. Inside: a 15px 650 `--text` title that states the fact ("QEMU is not installed on this PC") and a 13px
  `--text-2` sentence: why it is needed, what the fix does and asks (a Windows Yes box), and what to do after it. Text
  stays `--text`/`--text-2`, only the edge and fill are amber (TensorTailor's one-line `.warn-box` messages keep their
  amber text; this block holds a title, a paragraph and buttons, and amber text there reads badly). Then
  one button row: the fix as the only `.pbtn small` ("Install QEMU"), "Command" (`.sbtn small`, opens the same
  `.cmd` line with Copy inside the block) and "Check again" (`.sbtn small`, asks again and hides the block when the
  thing is found). An optional extra step that needs administrator rights or a restart is only SHOWN, as one muted
  12.5px line with its command in `<code>`; the app never runs it. The same block also appears where the action
  failed for this reason (the toast alone is not enough).
- Results from sister apps in the search (BootBay: the AI Toolkit apps on the same stick): under the page's own
  results, one `h2` "In the AI Toolkit" with a `--mono` count and the app name in `--muted` ("5 · GlyphGarage"), then
  the app's own list rows (BootBay `.item`: a 40px icon tile, the text, the buttons on the right): the item's title in
  `650 15px var(--mono)` when it is a command, else `--display`; one 13px description; a muted 12.5px line "App ·
  group · sub-group"; on the right `.copy` "Copy" and `.pbtn small` "Open in <App>" (opens the sister app at that
  item, `#hash` links only; the row's main action, as BootBay's Test and Run, follows "Long lists" below: quiet at
  rest, filled in the row with hover or focus). At most 20 rows per app, then a `.sbtn small` "Show
  all n"; a muted line at the end names the apps searched without a result and the ones that have no search index.
  When the page itself has no match, its sub line says so first ("Nothing on this stick matches. These are results
  from …"). Each app writes the shared file `search-index.json` next to its page (`{app, version, items: [{title,
  text, group, link, kind}]}`: `link` is `#` plus letters, digits and `_-.:~` (at most 120), `kind` is optional and
  `"command"` makes the title `--mono`; at most 8 MB); its build makes it and its tests check it. BootBay lists the
  apps it searches in `menu.json` `toolkit.apps` and reads `AI-Toolkit\<folder>\search-index.json`.
- Reference (as each part is built): BootBay `src/start.template.html` (`cmdPanel()`, then `#qemuWarn`); pictures
  `D:\AI\tools\Ventoy2TB\design\proposals\2026-12-04\mock-command.png`, `mock-qemu.png`, `mock-search.png`.

## Long lists, numbers, app cards, search mode and motion (agreed 2026-12-04, BootBay GUI review)
Four reviewers (GPT-6.2 Sol, Gemini 4 Neon, Claude Fable 5.2, Claude Opus 5.5) judged BootBay; the user chose these
after before/after pictures (`D:\AI\tools\Ventoy2TB\design\gui-review\2026-12-04\after-*.png`, `proposal.md`).
- **Long lists** (more than about 20 rows in groups; BootBay Test ISOs, Portable apps):
  - A toolbar of group chips under the sub line (Toolbar: 30 px, 12.5 px; a line icon of 14 px, the count in
    `--mono` 11.5 px `--faint`; "All n" first; `aria-pressed`; the chosen one `--accent-soft`, `--accent`, inset
    `--accent-ring`). It sticks to the top of the content (`position: sticky; top: calc(-1 * var(--content-pad-top));
    background: var(--panel)`, a 1px `--line` under it) and filters the list. At 1240 px or less the chips wrap to
    several lines, so there the bar is `position: static` and scrolls away with the list.
  - Group heading: the group's line icon (16 px, `--accent`), the name 650 12.5 px, uppercase, `letter-spacing: .05em`,
    `--muted`, then the count (the boot menu's "KEYS" style). The rows of the group carry the same icon.
  - One panel per group (`--panel-2`, `--elev`, radius 12px, `overflow: hidden`) with the rows inside it, no box per
    row: a row has no own fill, padding `10px 14px`, a 1px `--line` between rows, `--hover` on hover and
    `:focus-within`; icon tile 32 px.
  - Row actions are quiet: every button is `.sbtn small` at rest, the main one with an `--accent` icon. Only the row
    with hover or focus fills its main button (`--accent`, `--accent-text`). This replaces "one filled button per row"
    (variant B, the user's choice). A disabled button stays grey in every state. A secondary action that is clear
    from its icon (Show in folder) is a 30 px icon-only button with `aria-label` and `title`.
  - A long technical line (a file path) stays on one line with an ellipsis and the full text as `title`.
  - The buttons stay at the right of the row while the description can wrap beside them (13/18 px, never cut off).
    Only when the content column itself is 640 px or less (a container query on `main`, not the window width) they
    move under the text (`grid-column: 2; justify-content: flex-start`). Changed 2026-12-06 (BootBay redesign, the
    user's OK): the old "below 1240 px window" rule made every row twice as tall at 1100 px with room to spare.
  - A reason that holds for the whole page (a missing helper, a missing program) is said once at the top; the
    disabled buttons point to it with `aria-describedby`. A row's own why line is only for that row's own reason.
- **Numbers at the top of a start page** (stat boxes): a grid `repeat(4, minmax(0, 1fr))`, gap 12px; each box
  `--panel-2`, `--elev`, radius 12px, padding `14px 16px`; the number `700 26px/1.1 var(--display)` `--text`, under
  it a 12.5px `--muted` label. Only real facts the app can read (counts, free space); no box for a state the top bar
  already shows.
- **App cards** (a launcher of sister apps; BootBay AI Toolkit): a grid `repeat(auto-fill, minmax(280px, 1fr))`, gap
  12px; each card `--panel-2`, `--elev`, radius 12px, padding 16px, a 40 px logo square in that app's own
  `--logo-1/2/3` gradient (apps.md) with its white line icon, the name 650 15px `--display` with the version in
  12px `--mono` `--faint`, one 13px `--muted` sentence, and `.sbtn small` "Open". A missing app: `tag bad` "Missing".
  The one filled button of the page ("Open the AI Toolkit") sits at the right of the title.
  - **Apps of others** (agreed 2026-12-05, BootBay Start "Quick start"; the user chose the place "at the top, under
    the numbers" after pictures): the same card for a third-party app has no house gradient, so its 40 px logo square
    is `--accent-soft` with the line icon in `--accent` (no white ring). A row of such cards on a start page has a
    `h2.row-h` heading; a reason for the whole row (no helper) is one 12.5 px `--muted` line under that heading.
  - **App picture** (agreed 2026-12-05, BootBay AI Toolkit; the user chose "C" after a live example, then approved
    pictures of the real page): the card's first row is a button over the whole width (`grid-column: 1 / -1`),
    `aspect-ratio: 16 / 9`, radius 8px, `--sunken`, a 1px `--line` ring (`box-shadow`), `zoom-in` cursor, 8px under it.
    It shows a CUT-OUT of the part the app is known by (GlyphGarage: the calculator; TensorTailor: the model table),
    never the whole page: the sister apps share one house style, so whole pages look alike. Label and `title`: "Show
    the main page of <App> large". Hover adds a 3px `--accent-soft` ring; focus is the 2px `--accent` outline. It
    opens the Picture window (below). The picture is made by a tool in an EMPTY throw-away browser (no data of the
    user) from the newest tested build, dark theme, one per app, and a page with nothing in it at start (PromptPrism)
    is pictured with a built-in example loaded. A page whose CSP allows only `img-src data:` gets the pictures built
    in (`data:` URIs), never wider rules. A missing app keeps its picture.
- **Search mode** (a search over several views): while the box has text, no side-bar item is current
  (`aria-current` removed), the views' sub lines and tips are hidden, and one head line says what was found
  ("5 results for "ipconfig"", `role="status"`) with a `.sbtn small` "Clear the search". The matching words are
  marked with `<mark>` in `--accent-soft`.
- **Motion**: buttons, side-bar links, tiles, chips and rows change `background-color`, `color` and `box-shadow`
  in 120 ms (`cubic-bezier(.2, 0, 0, 1)`); a pressed button moves 1px down (`:active`); dialogs and menus fade in over
  160 ms. The house rule `prefers-reduced-motion: reduce` turns all of it off. A busy button shows a 14 px turning
  ring in place of its icon and has `aria-busy="true"`.
- **Compare list** (versions of one item in several places; agreed 2026-12-11, BootBay Sync with Umbrel, the user
  chose "C" after pictures of three layouts `D:\AI\tools\Ventoy2TB\design\sync-layout\2026-12-11\`): one row per
  item, never two rows for one thing (a program and its installer are one row, the file name in a 12px `--muted`
  line under the name). The Long-lists groups (heading with count, one panel per group, a 12.5px `--muted` sentence
  under a heading that needs one), with the group that needs the user first. Fixed grid columns (one value per
  column, `--mono` 12px, an empty side is "–" in `--faint`, the newer side `--marginal` 600) that line up across the
  groups under ONE column head in the Tables style; never "Label value · Label value" text in a row. The status is
  the last column, right-aligned; the common "nothing to do" state is `.tag.plain.faint`, so the rows that matter
  stand out. A short kind label (`Auto`: `--accent-soft`; `Check only`: `.tag.plain` look) has its own column. The
  head line is the time plus tags, never one long `·` sentence. At 1120px of content or less the column head goes
  and the values go under the name, each with a small label (the labels are visually hidden in the wide layout, so a
  screen reader always reads them). Test: every row's first value has the same left as its column head.
- Reference: BootBay `src/start.template.html` (as each part is built). Sister apps take these over when they are
  next changed, with the user's OK (the checker does not ask for them).

## Tabbed tool page, checklist cards and choice cards (agreed 2026-12-04, BootBay Windows Utilities; the user approved the picture)
Picture: `D:\AI\tools\Ventoy2TB\design\proposals\2026-12-04\mock-winutils.html` (+ `mock-winutils-repair.png`,
`mock-winutils-updates.png`). Built from Toolbar tabs, BootBay's list rows and the Setup warning.
- **Tabs that switch panes inside one view** (Repair, Install apps, Windows Update, Tweaks): the Toolbar tabs (32px,
  `role="tablist"`, arrow keys, Home/End, only the chosen tab `tabindex="0"`), each tab with a `--mono` 11.5px
  `--muted` count; under them one `role="tabpanel"` per tab (`aria-labelledby` its tab, `hidden` when not chosen).
  The chosen tab survives a redraw and is kept per tab (`sessionStorage`).
- **A row that changes the PC**: the BootBay list row with an amber caution label (`tag warn`, a warning icon) that
  says who asks: "Changes this PC · asks Windows first" (needs administrator rights) or "Changes your settings · asks
  first" (runs as the user). The main button of an admin row has a shield icon and says "Run as administrator"; a
  row that runs as the user has the play icon. The Command panel (above) shows the real command line, never only the
  inner command, and its label says the user needs PowerShell as administrator when that is true.
- **Checklist cards with an action bar** (choose several things, then one action; BootBay Install apps): a filter
  box + group chips (Toolbar sizes) with a "Chosen n" chip; per group an `h2` with a `--mono` count, then a grid
  `repeat(auto-fill, minmax(270px, 1fr))`, gap 10px, of `label` cards (`--panel-2`, `--elev`, radius 12px, padding
  `11px 14px`, a 16px check box with `accent-color: var(--accent)`, the name 600 + its id in 12px `--mono` `--muted`,
  one 12.5px `--muted` line). A chosen card: `--accent-soft` with an inset 1px `--accent-ring`. Under the grid a bar
  that sticks to the bottom of the content (`position: sticky`, `--panel`, `--pop`, radius 12px, padding `12px
  14px`): what is chosen in words, "Command" (`.sbtn small`) and the one filled button ("Install 3 apps"), grey with
  a why line when nothing is chosen.
- **Choice cards** (one of a few states of the PC; BootBay Windows Update Normal / Security only / Paused): a grid
  `repeat(3, minmax(0, 1fr))`, gap 10px, max 1100px, below 1180px one column (three cards with a button do not fit
  next to the sidebar at 1100px); each card `--panel-2`, `--elev`, radius 12px, padding `14px 16px`, a 650 15px
  `--display` name, a 13px `--muted` sentence, then either a `tag ok` "Now on this PC" (the current state, read from
  the PC; that card class `cur`: `--accent-soft` + inset `--accent-ring`, in forced colours a 2px `Highlight` border)
  or a `.sbtn small` that switches to it (a button under a tag: 8px gap). The grid is a `role="group"` with an `aria-label`; no
  `radiogroup` or `aria-checked` on the cards, because the cards hold buttons and two states can be true at once (a
  pause next to Security only): the tag says the current state in words, the buttons do the work (corrected
  2026-12-05, BootBay page review). Under the grid a `.tip` line that says how to go back.
- **Release check of an upstream project** (BootBay "New ideas from WinUtil"): one list row; it asks the network only
  when the user presses its button (never on page load); the remote text is shown as plain text only (`textContent`),
  links only after a strict pattern check; buttons "Copy chat message" (filled), "Check again", "Open the release
  notes".

## Cards in columns and text tabs in a card (agreed 2026-12-05, BootBay Bookmarks; the user approved the picture)
Pictures: `D:\AI\tools\Ventoy2TB\design\proposals\2026-12-05\bm-dark-1600.png` and `bm-light-1100.png`.
- **Cards in columns** (many cards of very different heights, such as link lists; never for cards that should line
  up in rows, which stay a grid like App cards): CSS columns `columns: 4 300px; column-gap: 16px` (4 at 1600 px, fewer
  as the window narrows; 2 at 1100 px; 16 px since 2026-12-06), each card `break-inside: avoid`, `margin: 0 0 16px`, `--panel-2`, `--elev`,
  radius 12px, padding `14px 16px 12px`, its name as an `h2` 650 15px `--display` (`overflow-wrap: anywhere`). The
  cards read down the first column, then the next: only for cards that do not depend on each other's order. A card
  shows its first 10 items, then a `.sbtn small` "Show N more"; after it the focus goes to the first new item.
  Group chips above the columns (Long lists) choose which set of cards shows.
- **Text tabs in a card** (a card whose items come in a few named groups): GlyphGarage's second-level text tabs
  (Two-level tabs, below) at the top of the card: a wrapping row, gap `4px 18px`, 600 13px `--muted`, padding
  `4px 0 6px`, a 1px `--line` under the whole row and 8px under it; the chosen tab `--text` with a 2px `--accent` line
  (`box-shadow: inset 0 -2px 0`). `role="tablist"` with `aria-label` "Tabs of <card>", each tab a `button
  role="tab"` with `aria-selected` and `aria-controls`; only the chosen tab has `tabindex="0"`; ← → step (wrapping
  around inside the card), Home/End; a click or key keeps the focus on the chosen tab. One `role="tabpanel"`
  (`aria-labelledby` the chosen tab) holds its items; the choice is kept per card.
- Check: at 1600 px at least 3 columns, at 1100 px at least 2, no sideways scroll, a tab click and the arrow keys
  keep the focus, contrast 4.5:1 light and dark. Reference: BootBay `src/start.template.html` (`.bm-cols`, `.bm-card`,
  `.bm-tabs`, `bmCard()`); UI checks `tests/ui-checks.js` (`bm`).

## Two-level tabs, topic jump bar, Back/Next and word cards (agreed 2026-12-05, GlyphGarage Network basics; the user chose "A: twee niveaus" and "Alle drie" after pictures)
Pictures: `D:\AI\tools\glyph-garage\design\pictures\gg53-tabbar-*.png` and `gg53-jump-*.png` (light and dark, 1600 and
1100 px). For a learning page with more topics than one Toolbar row holds at 1100 px (more than about 7).
- **Two levels**: the Toolbar tabs (`.seg`, `role="tablist"`, arrow keys, Home/End) hold the GROUPS in learning order,
  each with its number in `--mono` 11.5px `--faint` ("1 Basics"); the last group "Words" has no number. Under them,
  10px lower, the TOPICS of the chosen group as a second `role="tablist"` of text tabs: 600 13px, `--muted`, padding
  `4px 0`, gap `4px 18px`, a wrapping row; the chosen topic `--text` with a 2px `--accent` line under it. Both rows
  keep their choice (`sessionStorage`); a link to a topic opens its group first. Never more than about 7 topics in a
  group; a group with one topic shows no second row.
- **Tools of a room in groups** (agreed 2026-12-28, OmniKit Network, the user chose "2A" on a page with three labelled
  designs `D:\AI\OmniKit\design-060\index.html`): a room with more tools than one tab row holds uses the same two
  levels, the groups (no numbers: not a learning order) over the tools; a group opens the tool chosen last in it, a
  link to a tool opens its group, the arrow keys move inside one row. A guide page inside (Network basics) keeps its
  own group and topic rows under them.
- **A group row that does not fit** (agreed 2026-12-06, GlyphGarage GG 61, the user chose "A · two lines,
  left-aligned" after a live comparison `D:\AI\tools\glyph-garage\design\gg61-groups\index.html`): the group row
  wraps to a second line inside its Toolbar frame, left-aligned, never a sideways scroll:
  `.nbg-grps { flex-wrap: wrap; overflow-x: visible; width: fit-content; }`. At 1600 px it stays one line; the page
  test checks at 1100 px that every group tab is fully visible.
- **ARIA of the two levels** (agreed 2026-12-05, GlyphGarage GG 56, the user's choice after pictures; no visual
  change): each group is one `role="tabpanel"` (`aria-labelledby` its group tab) that holds the group's topic row and
  its topic panes, and the group tab's `aria-controls` points to it; each topic pane is a `role="tabpanel"` of its
  topic tab. A group with one topic: the group panel is the only panel (its pane has no role). A control shared by
  topics of two groups (a filter box) moves into the chosen group's panel, after its topic row. Every tab's
  `aria-controls` names a tabpanel labelled by that tab (page test).
- **Jump bar** (a topic with three or more sections): under the topic row, between two 1px `--line` rules, the label
  (12px `--faint`) and one 30px chip per section (`--panel-2`, 1px `--line-2`, radius 8px, 600 12.5px), a wrapping
  row in a `nav` whose `aria-label` is the label without the colon. The label (agreed 2026-12-05, GG 56, after
  pictures `D:\AI\tools\glyph-garage\design\gg56-pics\label-*.png`): "On this topic:" on a page with groups and
  topics, "On this tab:" on a page with one row of tabs (GlyphGarage Multimeter). A chip scrolls to its `h2` (smooth
  unless reduced motion) and moves focus to it (`tabindex="-1"`). `check_house_style.py` warns on another label.
- **Fault cards** (a symptom index of folding cards, GlyphGarage Common problems): while closed, the "what you see"
  preview under the name wraps to at most two lines, then "…" (13px `--muted`, `display: -webkit-box;
  -webkit-line-clamp: 2; overflow: hidden`), hidden while open (agreed 2026-12-05, GG 56, after pictures
  `design\gg56-pics\c-*.png`). The one-line summary of "Folding blocks" in a form stays one line.
- **Back / Next** at the end of every topic, over a 1px `--line` rule: `.sbtn` "← Back: <topic>" left and the filled
  "Next: <topic> →" right (across groups too); the first topic has no Back, the last no Next. It opens that topic at
  its top.
- **Word card**: a word link in the text (`--accent`, 600, dotted underline, `cursor: help`) is a `button` with
  `aria-expanded` and `aria-controls`; a click or Enter opens a small card next to it (`--panel`, `--pop`, radius
  10px, padding `12px 14px`, width 320px, never past the content edge): the word 650 14px `--display`, its one
  sentence 13px, and "All words →" (opens the Words topic at that word). A × button (`aria-label="Close"`), Esc,
  a click outside or another word closes it; focus goes back to the word. One card at a time; the reader keeps their
  place.
- Test: at 1100 px every group and topic is visible without sideways scroll; Next and Back follow the learning order;
  a word card stays inside the content and Esc returns focus; every tab controls a tabpanel labelled by it; a long
  fault preview shows two lines and hides the rest.

## Words list (a glossary on a page; agreed 2026-12-08, GlyphGarage GG 76-77; the user chose "C2 + C3" and the glow "B" after pictures)

- One list like a table in a scroll box (`.wl-box`: `max-height: 520px`, `overflow-y: auto`, own thin scrollbar,
  `--panel`, radius 10px, a 1px `--line` ring, `tabindex="0"`, `role="region"` with an `aria-label` that names the
  arrow keys). A sticky head row (11px, 600, capitals, `--faint`): Word | What it means | Topic (right-aligned).
  Columns `230px 1fr 150px` (180px / 130px at 1240 px or less); without topics two columns.
- A row: the word 650, an abbreviation's full name under it (`.wl-full`, 12.5px, 500, `--muted`), as its source
  writes it; a word that holds an abbreviation shows "MAC: Media Access Control". The sentence never repeats the full
  name. The topic link at the right. Rows A to Z (`localeCompare`), a 1px `--line` between rows.
- A letter bar above the box (`.wl-abc`, buttons 30px high, radius 8px, `--panel-2`): A to Z (plus "#" for a word
  that starts with a digit); a letter without a shown word is off (no border, `--faint`). A letter scrolls the box so
  its first word sits right under the head, and selects it. The page's filter hides rows; the letters follow it.
- The selected row glows: 8px of room at both sides (`margin: 0 -8px; padding: 9px 8px`), radius 8px only on the
  selected row, `background: var(--accent-soft)` and `box-shadow: inset 0 0 0 1px var(--accent-ring), inset 0 0 16px
  var(--accent-soft)`, no outline; the lines above and below it hidden. Hover: `--panel-2`. Forced colours: a 2px
  `Highlight` outline at -2px. A search jump to a word gets the same look.
- Keys: `↑` / `↓` move the selection to the shown row above or below (rows the filter hid are skipped; at either end
  it stays), `Home` / `End` to the first / last; from the box itself `↓` selects the first row in view. The box
  scrolls only as far as needed (set `scrollTop`; never `scrollIntoView`, it also scrolls the window). Modifier keys,
  PageUp / PageDown and Tab keep their own work.
- **More** after a sentence (`.wl-more`, 22px, `--panel-2`, accent text; pressed: `--accent-soft` with the ring) opens
  one small card of extra values in the word card's look; ×, Esc, a click outside or scrolling the box closes it and
  focus goes back.
- Test: the letter jump lands under the head; every arrow key case (Down from the box, both ends, Home / End, with a
  filter); the glow's colours, radius and side room; forced colours; More opens and Esc closes.

## Cards in a scroll box (a long card page kept short; agreed 2026-12-09, GlyphGarage Run commands, the user chose "D" after pictures `D:\AI\tools\glyph-garage\design\gg87\a12-*.png`)

- Every card shows its longer explanation always (no "More"), under the short line: `.dsc2`, 13px, line height
  1.45, `--muted`, 6px above it. The table view shows the same line in its description cell.
- All cards of the view sit in ONE scroll box (`.cmd-box`: `max-height: 600px`, `overflow-y: auto`, `--panel`, radius
  10px, a 1px `--line` ring as an inset shadow, `padding: 0 14px 14px`, thin scrollbar, `tabindex="0"`,
  `role="region"` with an `aria-label` that names the arrow keys and Page Up / Page Down; focus ring 2px accent at
  2px). The table view gets its own box. The group heading sticks at the top of the box (`position: sticky; top: 0`,
  `--panel` behind it); a table head row sticks the same way. "Good to know" stays under the box.
- The group chips above the box JUMP instead of filtering (`data-jump`, the filter code skips them): a chip scrolls the
  shown box so that group's heading sits at the top (set `scrollTop`; never `scrollIntoView`, it also scrolls the
  window). The chip of the group at the top of the box is marked (`aria-current="true"`: `--accent` background,
  `--accent-text`), also while you scroll. The page's filter word still hides cards; a chip whose group has no shown
  card is off (`disabled`, opacity .45), and a new filter word puts the box back at the top. The menu entry opens the
  page with the box at the top; a link to one card (`#tool:key`) shows it inside the box.
- Forced colours: a 1px `CanvasText` border on the box, a 2px `Highlight` outline on the marked chip.
- Test: every card has the longer line and it differs from the short one; the box height; each chip lands its group
  at the top and is marked while the page itself does not scroll; no card is filtered by a chip; filter → top and the
  right chips off; a card link and the menu entry.

## Diagrams (explaining pictures in SVG; agreed 2026-12-05, GlyphGarage Network basics, after the user's preview)
Pictures that explain how something works (a network, a cable, a boot order), drawn by the app's own code as inline
SVG; no picture files, no drawing library. Source: GlyphGarage `nbgFig()` and the CSS block `svg.nbg`.
- **One builder per app** makes every picture: `<svg class="<prefix>" width="W" height="H" viewBox="0 0 W H"
  role="img" aria-labelledby="<id>-t <id>-d">` with a `<title>` (what it shows, a few words) and a `<desc>` (the whole
  picture in one or two sentences, for a screen reader). The viewBox size is the width and height, so 12px text stays
  12px; CSS `max-width: 100%; height: auto` lets it shrink in a small window, never grow.
- **Ids**: every id inside a picture (title, desc, arrowheads, patterns) starts with that picture's own id, so two
  pictures never share one: a marker inside a hidden tab would hide the arrowheads of a picture on another tab. A
  test checks that no id is used twice on the page.
- **Colours only from tokens**, through classes in the app's CSS (`svg.<prefix> .node { fill: var(--panel-2); ... }`);
  no `fill="#..."` or `stroke="#..."` in the SVG. Boxes `--panel-2` with a `--field-line` stroke 1.5, radius 8. Every
  outline in a picture (boxes, table cells, headers, plugs, dashed guide lines) uses `--field-line` (3.3:1 or more),
  never `--line` or `--line-2` (about 1.4:1, under WCAG 1.4.11's 3:1; owner's choice A after a picture, 2026-12-05;
  `check_house_style.py` warns on an `svg.<class>` rule with such a stroke). The box
  that matters `--accent-soft` with an `--accent` stroke 2; lines `--muted` 2px; the path that matters `--accent`
  2.5px with an arrowhead. Status colours keep their one meaning: red (`--tight`) only for a fault, amber for a
  warning, green for good. A blocked or unused path is dashed `--faint`, never red. Groups that are not a status
  (VLANs) take the calm group colour slots (`--gN-tile` with `--gN-ink`), and say their name in words too.
  Real-world colours that carry meaning (the wire colours of a network cable) are app-only tokens in all three token
  blocks (light, dark from Windows, dark chosen), with a comment that says what they are; a white wire keeps a thin
  outline so it shows on a light page.
- **Text**: `--font` 12px for names (650 for the main name), 11px `--muted` for a second line, `--mono` 11.5px for
  addresses, commands and numbers; at least 11px. All text stays inside the viewBox (a test measures every text box)
  and never sits on a line or another text.
- **Caption**: the picture sits in a `figure` with a 12.5px `--muted` `figcaption` (max 80ch) that says what to look
  at; two pictures side by side are a two-column grid (one column below 1240px), each with a small `h3`.
- **Clickable parts** (a device that opens its tab): the part gets `cursor: pointer` and an `--accent` stroke on hover,
  and the same choices are real buttons in a row under the picture, so the keyboard and a screen reader can reach
  them; the picture itself stays one `role="img"`.
- **Dark and forced colours**: dark comes from the tokens by itself. In `@media (forced-colors: active)` boxes become
  `Canvas` with a `CanvasText` stroke, all text and lines `CanvasText`, so nothing depends on a colour alone (dashes,
  arrowheads and words carry the meaning).
- **Facts**: a number or name drawn in a picture follows the same source rule as the text around it.

## Animations (moving explaining pictures; agreed 2026-12-05, GlyphGarage GG 51/52, after working demos)
The user chose all four kinds and "every step picture" after live demos (`D:\AI\temp\gg-multimeter\anim-demo.html`,
`preview-netanim.html`, `preview-fibre.html`, `preview-poe.html`, `preview-179.html`). An animation is a Diagram
(above) that can move: the same builder, tokens, ids, text and facts rules.
- **Kinds**: (1) flow: current, light or power runs along a path (dashes or dots); (2) step by step: Previous / Next /
  Play, a packet moves, a table row appears, one part is highlighted per step; (3) slider: a value changes the picture
  live (Ohm's law, a PoE class, a distance); (4) click a part: a dial turns, the jacks in use light up.
- **Only SVG + CSS + a little JS** in the page: no library, no video, GIF or photo. One small engine per app drives
  every step picture (GlyphGarage: ~60 lines: packets along a polyline, cumulative show/hide, highlight, end
  "gone" or "drop").
- **The still picture is the start state** and is complete on its own; its `title` and `desc` stay. Nothing moves
  before the user presses Play or Next (no autoplay). Every loop has a Pause (WCAG 2.2.2); Play stops after the last
  step; an animation stops when its tab or page is hidden (cancel its frames and timers).
- **Controls under the picture**: `.sbtn small` Previous, Next and Play (the same button then says Pause), then
  "Step n of m" in 12px `--muted`. Under that a step box (`--sunken`, radius 8px, padding `8px 12px`,
  `aria-live="polite"`) with the step name in bold `--accent` and one or two sentences (`--accent-text` is only for text ON an accent fill;
  on `--sunken` it fails contrast). Previous and Next are
  grey (`disabled`) at the first and last step. A slider is a real `input type=range` with an `aria-label`.
- **A packet** is a chip: `--mono` 10px 600 on its fill, radius 3px, segments side by side (header, data, check).
  It moves at about 220 px a second, at least 0.7 s, and stops beside a box (its path is cut by half its width), so
  it never covers a name. Each step rebuilds its state from the start (Previous works the same as Next).
- **Colours**: the main packet `--accent` with `--accent-text`; headers and other parts by app-only tokens with a
  comment; red (`--tight`) only for a dropped or blocked packet (a fault). Real-world colours (fibre jackets, APC
  green, UPC blue, wire colours) are app-only tokens in all three token blocks. In forced colours a packet is
  `Highlight` with `HighlightText`.
- **Reduced motion** (`prefers-reduced-motion: reduce`): nothing moves; a packet appears at once at its end place,
  flows stand still; Previous / Next still tell the story.
- **Tests**: for every step (reduced motion on), no console error, every text inside the viewBox, and no packet
  over a text; after Play and a tab change no timer is left running.

## Packet list (a capture as Wireshark shows it; agreed 2026-12-05, GlyphGarage Wireshark W1, the user chose "A: Wireshark-kleuren" after pictures `D:\AI\tools\glyph-garage\design\gg58-pics\w1-*.png`)
A table of captured packets on a page that teaches a real program. It follows Tables above, with these changes:
- **Columns** as in the program: No., Time (when it matters), Source, Destination, Protocol, Length, Info, and a
  last column "Colour rule" with the rule name in words (600 11px), so the meaning never depends on colour alone. A
  "Capture" column (file name, 11.5px `--font`) only when rows from several captures stand in one list. Cells
  `--mono` 12px, padding `4px 10px`, one line with "…" (`text-overflow: ellipsis`, the whole text in `title`);
  numbers right-aligned. `table-layout: fixed` with fixed widths except Info, which takes the rest.
- **Row colours are the program's own default colours** (background and text), the real-world colours the reader
  will see in the program; the same in light and dark, as in the program. They are app-only tokens in all three token
  blocks with a comment naming their source (Wireshark: the `colorfilters` file of the checked version, 16-bit
  values divided by 257). Which rule colours a row is never guessed: the program says it per packet (TShark
  `--color -T fields -e frame.coloring_rule.name`), and the page's data stores that name; a test checks it against
  the saved capture output.
- **The chosen row** (the one the details or a step box talks about): a 2px `--accent` inset outline around the
  whole row, no other change; in an animation (Animations, kind 2) the row of the current step is the chosen row.
- **Wrapper**: 1px `--line-2` border, radius 10px, `overflow: hidden`, header on `--panel` as in Tables.
- Test: every row's rule name matches the capture data; every row is one line; no sideways scroll at 1100 px; the
  rule name is present in every row.

## Stream text and bar chart over time (agreed 2026-12-06, GlyphGarage Wireshark W3b; the user chose "Zo bouwen" after pictures `D:\AI\tools\glyph-garage\design\gg60-pics\w3b-*.png`)
- **Stream text** (a conversation as the program's "Follow" window shows it): a box like the Packet list wrapper
  (1px `--line-2`, radius 10px) with a top bar (the window name and its filter, 600 12px `--text-2` on `--sunken`),
  one block per chunk in the order it travelled, and a foot bar (the total, 400 weight). Body padding `8px 12px`, a
  6px gap; each block radius 6px, padding `4px 10px 6px`; a word label on top (who sent it and how many bytes, 600
  11px `--font`), then the text in `--mono` 12px/1.5, `white-space: pre-wrap`. Client and server get the program's own colours (Wireshark: client red, server
  blue) as app-only tokens `--<app>-cli-bg/-fg` and `--<app>-srv-bg/-fg` in all three token blocks, readable in
  light and dark (4.5:1); the word label carries the meaning, never the colour alone. Forced colours: a 1px
  `CanvasText` border per block.
- **Bar chart over time** (packets per interval, the program's "I/O graph"): an SVG Diagram (rules above) with one
  bar per interval, `--accent-soft` fill and a 1px `--accent` stroke; the part of a bar that is trouble drawn over it
  in `--marginal` (amber), with a legend of small squares and words under the chart; axis marks in seconds. A step
  picture (Animations, kind 2) walks it: the whole, the gap or peak explained with a dashed line and a short label,
  then the trouble. Values only from the program's own output (TShark `-z io,stat`), never drawn by hand.
- Severity tables (the program's "Expert Information") use plain Tables with Status labels (info, warn, bad) in the
  first column; Help draws its label rows from the same icon map as the page.
- **Command output** (what a command printed; GlyphGarage Wireshark W4, 2026-12-06, the same box as Stream text): the
  command first as a self-copying `button.kb` chip, then the box with the top bar "What it printed on our test
  computer" and a body (`display: block; overflow-x: auto`) with `<pre>` in `--mono` 12px/1.5, `white-space: pre`
  (columns stay as the program wrote them; a wide output scrolls inside the box, never the page). The program's
  messages (stderr) follow in a second `pre.msg` in `--text-2`, 6px apart. A command that shows the result (`capinfos`,
  `ls`, `cat`) gets its own chip and box under it ("Then … shows the result:"). A command that prints nothing says so
  in one sentence instead of an empty box. Every output is exactly what the command printed on the test computer
  (a script runs the list and a test compares it); only progress lines may be dropped, and the README says which.

## Page grid, opening page note and the drive link (agreed 2026-12-06, BootBay redesign "2+ · Quiet + depth"; page note style A agreed 2026-12-06, BootBay 16)
The user chose look 2+ after a mock with three looks and two independent reviews, and said yes to these rules for
every app (`D:\AI\tools\Ventoy2TB\design\redesign-2026-12-06\claude\proposal.md`, mock `mock2.html?c=4`). Later the
same day the user replaced the visible page heading with one opening page note, style A "icon + accent words", after
three styles side by side on one page ("precies goed"; build plan
`D:\AI\tools\Ventoy2TB\design\redesign-2026-12-06\build-plan-nohead.md`).
- **12-column page grid**: the content column is a CSS container (`main { container-type: inline-size }`); cards sit
  in `.g12 { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: 16px }` with spans 12, 8 + 4,
  6 + 6 or 4 + 4 + 4. Column changes use container queries on the content width (not the window): 8 + 4 becomes
  7 + 5 at 1000 px and 12 at 780 px; 6 + 6 becomes 12 at 780 px. Gap 16 px also between stacked cards.
- **No visible page heading** (apps with a side bar that marks the current page with `aria-current="page"`): the page
  does not repeat the side-bar name. Its content starts at the height of the first side-bar item, on every page.
  Each view keeps its `h1` as its first element, visually hidden (`clip-path: inset(50%)`, 1 px, `overflow: hidden`),
  so screen readers keep the page name; after a side-bar click the keyboard focus goes to that `h1`
  (`tabindex="-1"`). A count badge next to the hidden `h1` has `aria-hidden="true"`. No hint line, no right slot.
  Single-card tool pages keep their card `h1` ("Page and card").
  - **Focus ring on the page note** (agreed 2026-12-11, LensLoom 29; the user chose "B" after A/B/C live on one page
    `D:\AI\tools\lens-loom\design\focus-ring\index.html`; WCAG 2.4.7): the hidden `h1` cannot show its own ring, so
    while it has the keyboard focus the page's opening note shows it:
    `.view:has(> h1:focus-visible) > .page-note { outline: 2px solid var(--accent); outline-offset: 2px; }` (use the
    app's own view class). The next Tab moves into the page and the ring goes away; a mouse click shows nothing
    (`:focus-visible`). Not chosen: no ring at all (A), or the focus staying on the side-bar link with a live
    announcement (C). `check_house_style.py` warns when a page with a hidden focusable `h1` and a `.page-note` has no
    such rule.
  - **Search mode**: while a search shows results of several pages (`body.searching`), each page's `h1` shows
    again (24/28 px 700 `--display`, margin 20 px 0 10 px) and its count is read out; the page notes and their own
    reason boxes (`.note-why`) hide. A box that says why buttons in the results are grey (needs the helper, a missing
    program) stays, so the grey buttons keep their reason. After the search the `h1` is hidden again and the count gets `aria-hidden` back.
- **Opening page note** (`.view > .tip.page-note`): every page opens with ONE full-width note bar, never two stacked.
  A second note further down a page (`.foot-note`, such as "Preview in QEMU") has the same look, 16 px under what is
  above it.
  - **Surface and edge**: radius `--radius`, padding 14px 20px, margin 0 0 16px, the `.tip` shadow `--elev`;
    `--panel` in light (white, so it stands out from the page), `--panel-2` in dark. A straight 3 px full-height
    left bar (`::before`, never a curved `border-left` on a rounded corner): `--accent` = information, `--marginal`
    (`.warn`, background `linear-gradient(var(--marginal-soft), var(--marginal-soft)), var(--panel)`) = this page
    changes the PC. Never red (red = fault).
  - **Icon tile** (`.note-ic`, `aria-hidden="true"`): 36 × 36 px, radius 10 px, 18 px line icon (info circle or
    warning triangle), the size and look of `.card-icon`. Info: `--accent` on `--accent-soft` with an inset 1 px
    `--accent-ring`; warning: `--marginal` on the amber tint over `--panel` with an inset 1 px marginal ring.
  - **Text** (`.note-text`, `flex: 1 1 520px; min-width: 0`): one to three short lines, each its own `<p>`, 13.5/1.55
    px. Line 1 in `--text`, the others in `--muted`, all weight 400. A line of more than one sentence puts each
    sentence in `<span class="s">` (`display: inline-block`, separated by one normal space), so a line wraps only
    between sentences, also at a zoom of 125-150 %. A short question and its answer may share one group ("Frozen at
    a logo? Use Slow test instead."), but a line of more sentences is never one single group. 1-3 key words (`.k`: button or section names) in `--accent`
    (`--marginal` in a warning), weight 500; never bold white words. Links weight 500; in a warning `--text` with a
    `--marginal` underline (never accent on amber). Professional English, no marketing text.
  - **Right part** (`.note-end`, optional, `margin-left: auto`): ONE status label ("QEMU ready") or small `.sbtn`
    page actions; it takes no room while it holds nothing visible (`:empty` and `:has()`). A reason why buttons are
    grey never hides inside it: it stands in an amber `.warn-box` straight under the note.
  - **Forced colours**: `border: 1px solid CanvasText; border-left-width: 3px` on the note (the `::before` bar
    hides) and `border: 1px solid CanvasText` on `.note-ic`.
- **Drive line in the top bar** (`.top-meta`, only in apps that run from a drive): "Drive M: · updated 6 Dec, 01:19"
  (12.5 px `--muted`, `white-space: nowrap`, `:empty { display: none }`) straight left of the status pill, filled
  only from live data (empty until both the drive and the date are known); a Help row explains it. The search box
  has no maximum width (it fills the content column).
- **Drive link in the side bar**: at the bottom of the side bar one 32 px quiet link with a disk line icon and
  "Drive M: · 1.34 TB free" (12.5 px), radius 9px, inset `--line-2`; it opens the start page's disk card. Only in
  apps that run from a drive (BootBay); never a chart in the side bar.
- **Two-column rows in a card** (`.rows2`, BootBay USB stick check): an icon or dot column of 36 px, the
  label with at least 9em (`minmax(9em, 1fr)`, a long name breaks inside it) and the value at most half the row
  (`fit-content(50%)`, mono 12 px, breaks anywhere), so a long value wraps and never runs over its label; at 920 px of content and below the value stands under its label.
- **Card parts** (agreed 2026-12-06, BootBay 20 "USB stick check"; the user chose one card after three variants and
  approved the pictures `D:\AI\tools\Ventoy2TB\design\updates-2026-12-06\tile\usb-dark-1600.png` and
  `usb-light-1100.png`): ONE full-width card (span 12) for one subject that has 2-3 sides (BootBay: files intact, new
  versions online, last copy), instead of separate small cards that look like different subjects. The card head says
  the subject as a question or short line; each part is a `role="group"` with `aria-labelledby` its own `h3`
  (650 14px `--display`), a 12.5 px `--muted` line under it, and at most ONE `.sbtn` on the right of its head
  (`.part-head`: flex, padding `14px 20px 4px`, min-height 58 px); under it the part's `.rows2`. Parts stand side by
  side (`.parts`: grid `repeat(3, minmax(0, 1fr))`) with a 1 px `--line` between them, and under each other with a
  1 px `--line` above each next part when the content column is 1180 px or less (container query; narrower parts squeeze the label and value of `.rows2`). Never for parts
  that are not about the same subject; never a part without a heading. Reference: BootBay `src/start.template.html`
  (`.parts`, `.part`, `renderCheck()`, `renderNew()`, `renderUpdate()`); UI check `tests/ui-checks.js` (`home`).

## Status tiles (a row of states on a start page; agreed 2026-12-28, OmniKit Home, the user chose "1A" on a page with three labelled designs `D:\AI\OmniKit\design-060\index.html`)
- For a start page that sums up what needs the user (OmniKit Home: Updates, Stick health, Backup, Home server). At most
  4 tiles in one row, `repeat(4, minmax(0, 1fr))`, gap 12px; under about 1150 px of content they go 2 by 2.
- A tile is an `<a>` to the room or tab that holds the details (whole tile clickable, `title` = where it goes):
  `--panel` + `--elev`, radius `--radius`, padding `12px 16px 14px`, a 3px top line in the state colour (`--perfect`
  all well, `--marginal` needs a look, `--tight` a fault, `--line-2` not known), hover `--accent-soft`.
- Inside, three lines: the label with its 16px line icon (600 13px `--muted`), the value (700 22px, in the state
  colour; `--text` when not known), and one short line (12.5px `--muted`: what, when). No buttons inside a tile.
- The state is also in the words (OK, 2 ready, 4 days ago), never only in the colour. Not known (no helper, never
  checked): a `--faint` dash as the value and the reason as the line.

## Row fold (a long tool list kept short; agreed 2026-12-29, OmniKit Windows tools, the user chose look "4" on the picture page `D:\AI\OmniKit\review-2026-12-29\looks.html`)
- For a list of many tool rows (`.item` with a `data-key`) where each row has a name, one line of what it does, labels,
  and extra lines (notes, limits). The row shows its name, its first line and its labels; the extra lines
  (`p.why` without an id) open with a small arrow.
- The arrow is the card fold button (`button.fold`, 30px, chevron, `aria-expanded`, rotated -90deg when shut), placed
  FIRST in the row's buttons (`.acts`), vertically centred. `aria-label` "More about <name>" / "Less about <name>",
  `title` More / Less. Shut by default; a row that was opened stays open when the list draws again (by `data-key`).
- A line that says why a button is grey (a `p.why` WITH an id, tied by `aria-describedby`) always shows. A status row
  (a result, a check, no `data-key`) gets no arrow. Keyboard focus from search goes to the Run button, never the arrow.

## Fact values in the normal font (agreed 2026-12-29, OmniKit, the user chose look "5" on the same page)
- In a fact list (`dl.rows2`: label, value), the value is in the normal font, 13px, line-height 1.6. Only a path, a
  file name, a hash or a command inside a value is `<code>` (12px mono). Mono for whole sentences or plain words is
  never used.

## Topic list (a long guide as the chapters of a book; agreed 2026-12-29, OmniKit Network basics and Wireshark, the user chose look "7" on the same page)
- For a guide page with two-level tabs and a jump bar (see "Two-level tabs, topic jump bar, Back/Next and word cards")
  with many topics (20 or more). The group row, the topic row and the jump bar become ONE list in a left column of
  220px, gap 24px, with a 1px `--line` border on its right; the topic takes the rest (`minmax(0, 1fr)`).
- In the side menu's look: group headings 11px 600 uppercase `--faint` (number first: "1 Basics"); topics are buttons
  (13.5px `--text-2`, min-height 32px, radius 8px, hover `--hover`); the open topic `aria-current="true"` in
  `--accent-soft` / `--accent`, 600. Under the open topic its parts (the jump bar's headings) as smaller buttons
  (12.5px `--muted`) with a 2px `--accent-ring` line on their left; a click jumps to the heading.
- The list is sticky (top 8px) and scrolls on its own when it is taller than the window. Up and Down (Home, End) move
  through it. Back and Next stay at the end of each topic; a topic opened any way (Back/Next, a link, the search)
  marks its item and puts the focus on it. The tabs stay in the page, hidden, so links and tests keep their logic.

## New in this version (a card once per version; agreed 2026-12-29, OmniKit Home, the user chose look "9" on the same page)
- On the start page, ABOVE the status tiles, after the page note. A normal card: `.card-icon` tile (sparkle), h2 "New in
  this version", under it a small `--muted` line "<version> · shown once"; at the right of its head one small
  secondary button "Got it". The body is a plain list of three to five short sentences about what changed for the
  user (no codes, no file names), line-height 1.7. No fold arrow (Got it closes it).
- Shown only for a real version (never a dev build) with news written for it, once: Got it saves the news id in the
  settings that travel with the app and moves the focus to the first tile. Settings has one row to turn it off.

## Line width (agreed 2026-12-29, OmniKit, the user chose look "6" on the same page)
- Text in a card or a page note stops at about 100 letters: `main :is(.card, .pg-card, .page-note) p { max-width:
  100ch }`. Cards, tables, pictures, diagrams and buttons keep the full width. Centred text (an empty state, a drop
  area) keeps its centre with `margin-inline: auto`.

## Empty states and caution labels
- An area with nothing yet (no result, a stage not built yet): GlyphGarage's `.empty-state`, a 1px dashed
  `--line-2` box, radius 10px, padding 16px, muted 13px centred text. Say what will be there and how to get it (with
  the key, `<kbd>`), and offer one way on: a button (Load an example, only when there are examples) or a "Go to …"
  link (`a.sbtn`, no underline) whose click opens that stage and moves the focus to it in the side bar.
- A drop zone is NOT an empty-state box: a 2px dashed `--line-2` border, radius 12px, `--sunken`, min-height 240px,
  centred text, and a 36px picture line icon (stroke 1.5) in `--faint` above it. It always has a "Choose …" button
  (`.sbtn`, opening a hidden `input type=file`) in its text, for the keyboard (PromptPrism, LensLoom); a drop next to
  the zone is stopped on `window`, so Chrome never leaves the app to show the file.
- A side-bar item that is not built yet: a small "soon" tag (`--sunken`, `--faint`, 10.5px) with a screen-reader comma.
- A grey (disabled) main button gets a line under it that says why and what to do; that line is its
  `aria-describedby`.
- "Not a real result" (a test engine, an example): an amber label (`--marginal` on `--marginal-soft`), never red:
  red only means a fault.

## Check
- Look at every test picture in light and dark, at 1600 px and at a small window (1100 px): no horizontal scroll,
  no cut text, equal boxes, equal rows. Then a page-only picture of the user's Chrome (after their OK).
