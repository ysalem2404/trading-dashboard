# Dashboard review and UAT — data.json refactor, 28 Nov 2026

Paper trading and research only. Not financial advice. Agents do not trade through Fidelity and have no brokerage order path. Served over `python3 -m http.server` at `http://127.0.0.1:8765/` and exercised with Playwright-core against system Chrome.

Reviewed files: `dashboard.html` / `index.html`, `data.json` (schema_version 1, from the 28 Nov 2026 master report). Runner: `/workspace/trading-journal/tools/dashboard/run_review_repo.mjs`. Raw results: `review-results.json`.

Screenshots (re-rendered after the latest pass): `preview-dark.png`, `preview-light.png` (1440×1000), `preview-mobile-dark.png`, `preview-mobile-light.png` (390×1600), `preview-mobile-menu-open.png` (390×1600, drawer open), `preview-regime.png` (Regime section), `preview-health.png` (Portfolio Health section), `preview-fallback-error.png` (missing `data.json`).

## 1) Senior Dev + QA + UI/UX

| Item | Result | Notes |
|---|---|---|
| Data loads over HTTP | **Pass** | `fetch('data.json', { cache: 'no-store' })` succeeds; `data-ready="ok"`. |
| Responsiveness 1440 / 1024 / 768 / 390 / 360 | **Pass** | `scrollWidth` equals the viewport width at every size, both themes. No page-level horizontal scroll. |
| Theme toggle, `?theme=`, persistence, ARIA, keyboard, no FOUC | **Pass** (updated 28 Nov evening) | Dark is now the first-load default. The page no longer follows `prefers-color-scheme`. Toggle is 110×44px. See the theme-default pass below. |
| No JS console errors | **Pass** | Zero `console.error` / `pageerror` on the happy path (a silent favicon data-URI was added so Chrome does not 404 `/favicon.ico`). |
| Fallback: missing `data.json` | **Pass** | Error card names the 404, explains the `file://` gotcha, and shows `python3 -m http.server 8080`. KPI / main / extras cards are hidden. Paper-only label stays in the header and footer. |
| Fallback: malformed JSON | **Pass** | Error card says the file is not valid JSON and how to regenerate it. |
| Fallback: missing optional section | **Pass** | Payload without `scanner`, `discovery` or `black_horse` still renders the score and shows **n/a** in the empty modules; the page does not break. |
| XSS-safe rendering | **Pass** | `<script>` and `<img onerror>` in ticker, rationale and headline render as text (`textContent` / `createElement`). `window.__xss` stays unset; no injected nodes. |
| Clean Fintech polish | **Pass** (updated 28 Nov evening) | Navy canvas. Dark mode uses slate cards (`#13203A` / `#18284A`) and light text, not white cards. Light mode keeps white / light-grey cards. |
| Left sidebar navigation | **Pass** (28 Nov evening) | Desktop 240px sidebar (collapses to a 72px rail and persists). Tablet is a rail. Phone uses a 44px hamburger and an off-canvas drawer (Esc, overlay, nav click, focus trap). Scroll-spy sets `aria-current`. |

## 2) Senior Trader Analyst UAT

Programmatic DOM-vs-`data.json` check (every displayed mover, unusual-activity row, idea, account score, gap share, roadmap action, list average, Black Horse name and discovery move).

| Use case | Result | Notes |
|---|---|---|
| Score and regime | **Pass** | 62.6 / 100, IMPROVE, Risk-off, composite −0.43 (prior −0.61). Matches `data.json` and the Friday report. |
| Movers and flags | **Pass** | 9 red / 30 amber, alert YES. Top eight official moves and unusual volume (EEMA 6.1x, signal “by 01:00 PM” — the multiple is no longer repeated). Close scan labelled n/a. |
| Opportunities and rationales | **Pass** | All nine PM Ideas, including LLY 77.7 heroic, DV 73.6 less than history, TOST 73.0, ANET 72.8 stretched, SHEL 71.4 stretched, with official `fit` text. |
| Portfolio health | **Pass** (updated 28 Nov evening) | Official Judge scores stay 62.6 on scored holdings only. Every UTMA and SEP-IRA holding is listed with weight and status. FXNAX shows Bond check 90 (green), not a Judge score, in both accounts. Cash is labelled Cash (MM), not SPAXX. Improve actions are concrete and in plain language. **No account dollar balances** on the page or in `data.json`. |
| Useful as a paper/research copilot | **Pass** | Data date, holdings freshness (read 2026-11-26, 1 trading day old) and “Paper / research only · Not financial advice” are in the header and footer. Gaps (close, prior score, 13F, sizing) stay n/a. FXNAX is held and is no longer listed as a data gap. Every DOM value matched `data.json`. |

## Fixes applied in this pass

1. **Dynamic data no longer baked into the HTML.** The page fetches `data.json` and renders with `textContent` / `createElement` only.
2. **Duplicate volume multiple** (“6.1x” and “6.1x volume”) is gone. The Rel Vol column shows the multiple; the signal is a time window such as “by 01:00 PM”.
3. **Account dollar balances omitted** from `data.json` and the UI (scores, coverage percentages and list averages remain).
4. **Unclosed `@media (max-width: 640px)`** after the earlier tablet-stack edit had left the error-state CSS inside the phone breakpoint, so the 404 card still showed empty KPI modules on desktop. The query is closed; error CSS is global. Re-tested at 1440px.
5. **Error card leftover “Loading dashboard data…”** headline is cleared when a load fails.
6. **Favicon data-URI** so a missing `/favicon.ico` does not show up as a console 404.



## Theme default pass — 28 Nov 2026 evening

Live GitHub Pages (`https://ysalem2404.github.io/trading-dashboard/`) was showing a Light look (white cards). Diagnosis:

1. First-load JS order was `?theme` → `localStorage.te-dashboard-theme` → `prefers-color-scheme` → Dark. A device in Light mode, with no saved toggle, loaded Light.
2. A stale `te-dashboard-theme=light` value from an earlier visit or UAT click could also force Light.
3. There was no `@media (prefers-color-scheme)` CSS block. `:root` already included the “dark” token set, but that set used **white / soft-blue cards and dark ink** (`--card: #F4F7FB`, `--ink: #122033`) on the navy page, so even a correct Dark theme looked like Light blocks.
4. `<html>` had no static `data-theme="dark"`, so a failed or delayed script left the page without an explicit theme.

Fixes applied:

- Choice order is now `?theme` → saved `localStorage.te-dashboard-theme-v2` → Dark. `prefers-color-scheme` is ignored in JS and is not used in CSS.
- New storage key discards stale `te-dashboard-theme` values.
- Default (dark) palette lives on `:root` (and `html[data-theme="dark"]`); Light overrides live only under `html[data-theme="light"]`. `<html lang="en" data-theme="dark">` is set in the markup. `color-scheme` is `dark` / `light` accordingly.
- Dark cards are navy/slate (`#13203A` / `#18284A`) with light text (`#F4F7FB`) and AA ink-on-tint badges. Light mode is unchanged (light-grey page, white cards, dark text). The toggle still writes the user’s choice and survives reload.

Re-tested over `python3 -m http.server` at `http://127.0.0.1:8765/` with Playwright, including `colorScheme: "light"` and `"dark"` with empty storage (both must render Dark), toggle → Light then reload, `?theme=light`, no console errors, and overflow at 390 and 1440. Previews were re-rendered after the fix.



## Sidebar navigation pass — 28 Nov 2026 evening

The dashboard now has a professional left sidebar in the Clean Fintech look (deeper navy in Dark, white in Light) with a teal active indicator.

Nav items (inline SVG icons) scroll smoothly to: Overview, Scanner, Opportunities, Regime, Portfolio Health, Black Horse / Lists (hidden if that data is absent), Discovery, and Report. Each section has an id and `scroll-margin-top`. IntersectionObserver updates the active item (`aria-current="page"`).

A dedicated Regime section shows the live label, composite / prior, as-of date, and the eight real mesh components from the Friday signals file (`SPY / TLT`, `HYG / LQD`, `Copper / Gold`, `DXY`, `VIX term`, `VIX level`, `Breadth`, `Trend`). A Report section lists the data date, holdings freshness, headline, generated / exported times, sources, gaps and notes. No values were invented.

The single theme toggle sits at the bottom of the sidebar with the data date and the paper-only note. Brand at the top is “Trader Expert” plus a small Paper badge. Dark remains the first-load default.

Re-tested over `python3 -m http.server` at `http://127.0.0.1:8765/` with Playwright: no overflow at 1440 / 1024 / 768 / 390 / 360 in both themes; nav clicks scroll to the right section; scroll-spy updates; collapse persists after reload; the mobile drawer opens and closes with Esc, the overlay and keyboard (focus trap + nav click); no console errors; DOM-vs-JSON and fallbacks still pass.



## Regime bar colour pass — 28 Nov 2026 evening

The Regime component bars were all grey even though the right-hand labels read “red”, “grey” or “green”. Root cause: `renderRegimeSection` called `barRow(name, width, fillBand, valueText)` but `barRow` is `barRow(name, widthPct, valueText, fillBand)`. The colour name was written as the value label, and the numeric display (`-0.70`, `+0.90`, …) was passed as the fill class. `band()` does not recognise those strings, so every fill fell back to `.bar-fill.grey`. List-average, gap-contributor and score-gauge bars already used the correct argument order and were not affected. Also added a `.bar-fill.teal` rule so a teal status would colour correctly if it appears.

After the swap, fills use `#D64541` (red), `#2E9E5B` (green) or `#8A8F98` (grey) according to the sign of the component, and the value column shows the real display figure. Width remains `|value| × 100`. Re-tested in Dark and Light at 1440 and 390: every row’s computed `background-color` and width matched; no console errors; existing overflow, theme, nav, DOM-vs-JSON, fallback and XSS checks still passed.

## Remaining known issues

- Official close scan, prior score, sizing/stress and 13F stay n/a (same as the Friday report). FXNAX is held; it is not a data gap.
- Desktop 1440×1000 and mobile 390×1600 screenshots still clip content below the fold (vertical scroll only).
- NTSK sector is n/a in Discovery (source field was NaN).
- Black Horse ADP notes still contain a company fundamental (“FCF $6.5B”) from the ratings file. That is not an account balance.
- Opening the HTML as `file://` is expected to fail; the error card tells you to use `python3 -m http.server` or GitHub Pages.

## Local test and publish commands (not run)

```bash
cd /workspace/trading-journal/dashboard-repo
python3 -m http.server 8080
# open http://127.0.0.1:8080/

# regenerate data from a later master report, then refresh the browser
python3 /workspace/trading-journal/tools/dashboard/export_data.py --date YYYY-MM-DD --data-out /workspace/trading-journal/dashboard-repo/data.json

# The repo is public and GitHub Pages is on. Do not recreate it as private.
# https://github.com/ysalem2404/trading-dashboard
# https://ysalem2404.github.io/trading-dashboard/
```


## Portfolio Health and FXNAX pass — 28 Nov 2026 evening

Validated the current Judge math before any score change. FXNAX and cash are held and are excluded from both the numerator and the denominator of the official Judge average. Remaining weights are renormalized to 100% of scored money. They are not scored as 0 and they do not pull 62.6 down. Code path: `judge_pricedin/roadmap.py` `wscore` / `contributions`, and `build_dashboard.py` `account_weighted_scores`. Official scores are unchanged: UTMA 62.63, SEP-IRA 62.63, combined 62.63 (displayed 62.6). Coverage is 78% / 89% / 87.5%. If FXNAX had been scored as 0, the figures would have been 55.06 / 55.98 / 55.84 — that is not how 62.6 is built. Blending the separate Bond check (90) into the headline would have lifted the scores to 65.94 / 65.54 / 65.60 without any equity change, so that mix was left informational only.

The official Judge score stays 62.6. Wording, the holdings table, and a separate Bond check were added so FXNAX cannot be misread as a missing position or a gap.

FXNAX Bond check (not a Judge score): **90 / 100, green**. Parts (0–20): cost 20, yield 16, duration 18, tracking 20, trend and regime 16. Expense ratio 0.025%, 30-day yield 3.91%, duration 3.9 years, AGG yield 4.11%. Total returns through 2026-11-27: FXNAX 1-month +0.54%, 3-month −0.54%, YTD −0.64%, vs 200-day −0.31%; AGG 1-month +0.51%, 3-month −0.58%, YTD −0.33%. Role: bond ballast in the current risk-off regime. Cash is shown as Cash (MM); the holdings file does not name SPAXX.

Improve actions (paper ideas, not trade instructions): Swap INTC into LMT in the UTMA (combined +0.14, UTMA +0.96); Sell FCX in the UTMA for the tax loss and park it in FSKAX (combined +0.05, UTMA +0.32); Keep FXNAX at 10.6% of the SEP-IRA and 10.7% of the UTMA (no change to 62.6); Hold UTMA cash (11.3%) until after Dec 9–11; Keep FSKAX and FTIHX as the core (96% of the 27.4-point scored-sleeve gap).

Re-tested over `http://127.0.0.1:8765/` with Playwright: FXNAX visible in both accounts; every UTMA and SEP-IRA holding listed; DOM-vs-JSON (including `action.text`) passed; no banned words in rendered health text; no overflow at 390 or 1440; no console errors; theme, nav, regime bar colours, fallbacks and XSS still passed. `preview-dark.png` and `preview-health.png` were re-rendered.
