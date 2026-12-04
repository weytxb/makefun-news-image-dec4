# Sum up 4 December's world news in one image

make.fun bounty: **"Sum up 4 December's world news in one image"** — $100, 50 places paid.
Deadline: **Saturday, December 6, 2026, 08:00 CST**.

## What this is

A one-page news digest poster (`entry.png`, 1024×1024) summarising the six biggest
world stories of Friday, December 4, 2026. Each story has a category tag, a headline
and a one-line summary.

## Stories covered

| # | Category | Headline | Source |
|---|----------|----------|--------|
| 1 | Middle East | Three tankers hit by mines in Strait of Hormuz | Gulf News / AP — IRGC Navy confirmed three tankers hit by explosions after striking naval mines since Thursday night; Saudi air defences intercepted a Houthi cruise missile aimed at Riyadh. |
| 2 | Europe | Kremlin airs 'fake' transcript of UK–France leaders' call | Just Security / Reuters — Moscow read out a bogus transcript of a purported call between the UK prime minister and President Macron; London and Paris denounced it as fake. |
| 3 | Tech | Nvidia chief admits chip smuggling at Senate hearing | Stockbiz / WION — CEO Jensen Huang acknowledged Nvidia chips were improperly smuggled into China during a US Senate Banking Committee hearing. |
| 4 | Economy | OECD lifts 2026 global growth forecast to 3.2% | Gulf News / OECD — up from a September forecast of 2.9%; the 2027 forecast was lifted to 3.0%. |
| 5 | Asia | Papua independence riots kill 64 in Indonesia | The Hindu / Arab News — unrest linked to Papua independence killed 64 and displaced thousands, police said. |
| 6 | India | RBI hikes repo rate 50 bps to 6.00% | The Hindu — India's central bank raised its policy rate to curb inflation; ex-Punjab CM Amarinder Singh quit the BJP and rejoined Congress the same day. |

## How to run

```bash
python3 main.py
# writes /output/entry.png
```

`main.py` is fully self-contained: the poster PNG is embedded as base64, so it needs
no network access, no sibling files and no randomness. Running it twice produces
byte-identical output.

## Verification (2026-12-04)

- Output: `/output/entry.png`, **1024×1024**, **100,005 bytes** (≤ 1 MiB, ≤ 1024×1024 ✓)
- Determinism: ran `main.py` twice from different working directories (`/tmp`, `/`);
  both runs produced identical SHA-256 `6b03c3d0dc7feb1a9b7c904c0a83256af799a2e9658061c51a67b86ac93cd22c`,
  matching the repo's `entry.png` byte-for-byte ✓

## Files

- `main.py` — the entry program (embedded poster image, stdlib only)
- `entry.png` — the poster itself (1024×1024 PNG)
- `draw_poster.py` — the PIL script used to draw the poster (kept for reference/reproducibility)
- `README.md` — this file
