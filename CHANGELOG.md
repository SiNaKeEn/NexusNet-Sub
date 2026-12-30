# Changelog

## 3.6.4
- **Subscription status card**: the home status card now shows three facts at a glance: status (active / expiring soon / expired / inactive), expiry date (Jalali) and days left, above the live countdown.
- **Usage forecast**: based on the daily average since creation, the page estimates how many days the remaining data lasts. If the data lasts until expiry it says so; if there is not enough data (no creation date, fresh sub, unlimited or full quota) the forecast stays hidden. Profile row stays in sync.
- **Configs: search, grouping and favorites**: search box (normalizes Arabic ي/ك and Persian digits, matches country names), country grouping with collapsible headers and flags, A–Z mode, starred favorites saved in `localStorage`, count line, and a clear empty state with “Show all”.
- **Per-device setup guide**: the “How do I connect?” guide now shows steps for the visitor's OS (Android, iOS, Windows, macOS, Linux) with a device tag.
- **Visuals**: new status facts, forecast strip, config toolbar, chips and star states follow the existing cyan/blue brand; no new looping animations.

## 3.6.3
- **Quick add (افزودن سریع) now shows exactly two apps per OS** (Android, iOS, Windows, macOS, Linux, …):
  - two recommended apps from PasarGuard → both are shown;
  - one recommended app → it is shown plus one random app of the same OS;
  - no recommended app → two random apps of the same OS;
  - if the panel has fewer than two usable apps for that OS, the second slot is filled from the built-in list for that OS;
  - a panel app without `import_url` still works if its name matches a built-in app (the deep link is built automatically).

## 3.6.2
- **Quick add (افزودن سریع) fixed**: if the panel apps have no import link (or the panel sends no `import_url`), the page now falls back to its built-in one-tap links (Happ, Hiddify, V2Box, v2rayNG) built from your sub link. Panel deep links are validated before use, so the quick-add button is never empty.
- **Glass orb motion**: rotating conic halo, two orbiting sparkles, a moving glass shine, a glowing dot that follows the end of the ring, and a ripple ring on tap (respects reduced motion).
- All subscription screenshots in `docs/` were regenerated again for 3.6.2.

## 3.6.1
- **PasarGuard page no longer shows Upload/Download**: PasarGuard reports one total number only. The stat cells now show **Used · Remaining · Total used · Daily average** (empty cells are hidden; safe for old `pgcells=xui` configs). No fake “Uploaded —” or “—%” cells appear.
- **Text fixes (Persian)**: more formal/consistent headlines and warnings (“حجم تمام شده؛ وقت تمدید است”, “{p}٪ از حجم باقی مانده”, “درصد مصرف / درصد مانده”).
- **Recommended apps tag is localized** (پیشنهادی / Recommended) instead of hard-coded `REC`.
- **Safer app description parsing** when a panel app sends a plain string instead of a `{fa, en}` object.
- **Safer PasarGuard date fields**: if `expire`, `online_at` or `created_at` arrives as text/number instead of a datetime, the template no longer fails; it passes the value through as-is.
- **Layout & motion polish**: notice bar text wraps cleanly with the “More” link, hero badge wraps on narrow screens, primary stat cell gets an accent glow, app groups animate in with a short stagger, theme switches fade, and mobile browsers get a live `theme-color`.
- **Refreshed screenshots**: all subscription screenshots in `docs/` (`pg.png`, `xui_blue.png`, `xui_unlimited.png`, `xui_red.png`, `light.png`, `apps.png`, `apps_pg.png`, `configs.png`) were regenerated from the 3.6.1 themes.

## 3.6.0
- **PasarGuard apps now come from the panel**: reads `Settings → Subscription → Applications` (`apps`), including name, icon URL, Persian/English description, Install download link and one-tap Add link. Recommended apps are starred and shown first. The built-in list is used only when the panel has no apps.
- **Fixed empty configs on PasarGuard**: if the panel sends no `links`, the theme automatically fetches `<sub-url>/links` (same origin) and renders the configs. If that is disabled too, it shows a clear hint with Retry and Copy sub link buttons instead of an empty box.
- **Fixed PasarGuard status/date/info parsing**: status is read from `.value` as well as plain strings, `#debug` no longer leaks into copied sub links, and `announce_url` adds a “More” link in the notice bar.
- **Nicer UI**: richer glass cards and hero glow, hover/press feedback, improved app rows with descriptions and icons, styled empty states, and an updated Apps screenshot (`docs/apps_pg.png`).
- **Terminal can no longer get stuck uninstalled**: `install.sh` now installs the bundled `nxt-sub` when run from the extracted zip (works offline), automatically tries the `Themes`, `Template`, `main` and `master` branches for online installs, stores bundled themes in `/usr/local/share/nxt-sub`, and `nxt-sub` falls back to those bundled files when the network is unavailable.
- **`nxt-sub` fixes**: `SUBSCRIPTION_PAGE_TEMPLATE` is added when missing, install errors now stop with a clear message, `doctor`/`status` detect panels correctly, and `--ref` updates all download URLs.
- Added `bun build.mjs` as a no-Python build option (same output as `python3 build.py`).
- Added `UPLOAD-GUIDE.fa.md` with ready GitHub description, topics and upload steps.

## 3.5.0
- **PasarGuard now uses the same four stat labels as 3x-ui** (Downloaded · Uploaded · Used · Remaining). PasarGuard only reports one total, so *Downloaded* shows the total and *Uploaded* shows `—`; `pgcells=simple` gives Used · Remaining · Used % · Remaining %.
- **`nxt-sub` rewritten**: dashboard with panel status, settings editor for every text/link (title, bot, support, renew, channel, notice, footer, accent, logo, default language/theme, PasarGuard cells) with validation and instant apply, backups browser, uninstall, `doctor` + `fix`, non-interactive `set/get/config/apply`.
- New optional page elements: channel button, footer line, default language/theme.
- Themes carry a version stamp; `nxt-sub` shows installed vs CLI version.
- Removed the optional Google Fonts request — the themes now make **no third-party requests**.

## 3.4.x
- Stat cells: icon + label top-right, value bottom-left. Blue theme only; the whole page turns red when the service is disabled / finished / expired.
- PasarGuard fixes (status, lifetime row, `#debug`), app-logo embedding pipeline (`src/appicons/`), dead code removed.

## 3.1
- Dashboard & apps layout, 3D glass orb (tilt, tap-to-splash), count-up numbers, live countdown, headline sentence, accordion apps with Install/Add buttons, sliding nav, auto light/dark.

## 2.2
- Liquid-glass orb engine, no CDN (inline SVG icons, built-in QR), safe storage, real status badge, safer installer.
