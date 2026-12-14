# Day logs of the apps (the owner's choice, 2026-12-14, chat "BootBay 42")

Every app that runs from the BootBay stick (BootBay, GlyphGarage, PromptPrism, TensorTailor, VoiceVane, LensLoom)
writes a day log, so that Claude can check itself when the owner says "check de log files" in the BootBay chat.
BootBay has it since commit a64ded0; the reference code is `D:\AI\tools\bootbay\stick\_Start\scripts\bootbay-log.ps1`.

## Place and size
- `<stick>\Documents\Logs\<App>\<yyyy-MM-dd>.log`; the same app run on the PC writes `D:\AI\Logs\<App>\`.
- One file per day, kept 7 days (the first line of a day deletes older `<date>.log` files), at most 1 MB a day (the
  last 2 KB hold one WARN "This day log is full", then nothing more that day).
- An app the owner does not use writes nothing. A log write that fails is skipped; it never stops the app.

## One line
`HH:mm:ss  KIND        Part        text` (invariant time, UTF-8 without BOM, one line per entry: line breaks removed).

| Kind | When |
|---|---|
| RUN-START / RUN-END | Every run or job, with a 6-character id; the end says OK or FAILED and the seconds. |
| ACTION | What the app did (copied, made, opened, saved), one line with the result. |
| PROMISE / BROKEN | What the run must achieve (an agreement with the owner), and BROKEN when it did not. |
| ERROR / WARN | Every error, also an unexpected one (a catch-all: `window.onerror` + `unhandledrejection` in a page, `sys.excepthook` in Python, `trap` in PowerShell), with the file and line. |
| CLICK-MISS | A click that did not work out: a grey button, a button that gave an error or "Missing", the same button many times fast. A normal click that works is not written. |

## Never in a log
Network paths, Tailscale (100.64.0.0/10) and private addresses, the user folder (`%USERPROFILE%`), passwords, keys,
and what the owner types, dictates or makes (prompts, dictated text, picture prompts, bookmarks, GlyphGarage text):
only that it happened, and its length or size. Use the same cleaning rules as `Protect-LogText` and test them with
fake secrets.

## How a web page writes (GlyphGarage, PromptPrism, TensorTailor)
A page cannot write a file itself. Opened from Start, it sends its lines to the BootBay helper, which cleans and
writes them; without the helper it keeps them in localStorage and sends them the next time the helper is there.
The helper action for this is built in the BootBay chat first; each app then adds its small part in its own chat.

## Who does what
- The BootBay chat is the hub: it runs `_Start\scripts\logs-review.ps1`, fixes BootBay, and sends a note with the log
  lines to the newest chat of a sister app that has a problem. The owner never has to explain it twice.
- Each app chat builds the logging of its own app and fixes what the notes name.
