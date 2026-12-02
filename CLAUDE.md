# Productivity Lens – project notes for Claude

Productivity spotlights on Bursa Malaysia listed companies, built from annual and sustainability reports.
Output is in English and Bahasa Melayu.

## Working with the user
- The user writes in Bahasa Melayu (mixed with English). Reply in Bahasa Melayu.
- When the user asks you to check something, check it yourself with your tools and report the result.
  Do not ask the user to check it for you.
- This repository is **public**. Never commit internal data, the real Ledger, unapproved drafts,
  staff names or emails. Keep those in Drive/SharePoint.

## Repository layout
- `.claude/skills/` – the seven Productivity Lens skills (use them, do not rewrite their logic):
  `pl-ledger` (Ledger/Rules, intake), `pl-evidence` (PageMap, quote audit), `pl-calc` (8 indicators, DTF),
  `pl-bm` (Bahasa Melayu Content file), `pl-lint` (house rules), `pl-render` (PDF, PNG, newsletter HTML),
  `pl-classify` (productivity test: Claude answers fact questions F1–F6, `classify.py` decides the labels).
- Never label initiatives (counted, Tier, Grade, Evidence type) by judgement: use `pl-classify`.
- `.claude/agents/` – four project agents that drive the skills for a new sector or company, run in order, one company at a time:
  `pl-report-trimmer` (PREP, PageMap) → `pl-data-extractor` (EXTRACT, labels via `pl-classify`) → `pl-number-checker`
  (independent audit, report only) → `pl-site-updater` (adds the approved story to `site/index.html`, preview first).
  Stop after the checker so the user can review.
- `.claude/skills/` and `.claude/agents/` also hold general ECC skills and agents, copied in (not the `ecc@ecc` plugin), hooks off
  (see `.claude/ECC-INSTALL.md`). For any Productivity Lens work, the `pl-*` skills and agents always win over a similar ECC one.
- `private/` is git-ignored: Drive copies and real gold sets live there, never in commits.
- `inbox/`, `ledger/`, `data/`, `content/en|bm/`, `output/`, `templates/`, `scripts/`, `docs/` – workflow folders.
- `site/index.html` – the live Productivity Lens website (Home, Stories, Ideas library,
  How we check, EN/BM toggle; story data is embedded in the file). Written for newcomers: short human
  headlines (`HL`) with the data headline as the deck; story order = results → what they did → what you can
  try → the numbers; plain labels (Measured result / Scale only / Described only; Core / Supporting /
  Resource move); a five-term glossary; specialist method folded at the end of "How we check". `site/assets/` holds the favicon and the social preview image (`og-image.png`, 1200×630).
- Website wording rules: no internal workflow text on public pages (no Playbook versions, REDO, "full run");
  no "x of y" wording; BM page references use "hlm."; story lists are alphabetical; text at least 13px.
- `site/` is exactly what the user hosts on Cloudflare Pages – the website must always keep working.
- Companies re-done under Playbook v1.12 are applied to the website as one data block per company, placed just
  before `function route(){` in `site/index.html`, built from the approved Content / Content_BM files
  (done: Dutch Lady 3026 Content_v6, Farm Fresh 5306 Content_v7). Stories may have 0–3 lessons (R045).
- Retail stories (MR DIY, Eco-Shop, 99 Speed Mart, AEON 6599, MyNews 5275) live in the `RAW` array (same shape as 99 Speed Mart),
  with `EVID`/`CALCW`/`PROG` lines after `PROG["99-speed-mart"]` and not-counted names in `NC12`. AEON and MyNews added 2026-12-02
  (user approved all decisions). Retail has five companies but the frontier stays pending until 20 company-years (FY2022–FY2026).
- Rendering in cloud sessions: `export PL_CHROMIUM=/opt/pw-browsers/chromium` before `pl-render` scripts.
- `scripts/requirements.txt` – Python dependencies (kept out of the repo root so Cloudflare Pages does not try to install them) (`python -m playwright install chromium` for rendering).

## Personal project, newsletter and downloads (2026-11-14)
- Productivity Lens is a **personal project**: no MPC logo, name or branding anywhere on the site or outputs.
  (`docs/` still mentions MPC in two lines; the Drive copies are the source, change them there first.)
- Reviewed stories (Review sheet status Verified) get a "Reviewed" note and EN/BM PDF downloads from
  `site/spotlights/` (`PDFS` map in `site/index.html`). Only add a PDF there after the user verifies it.
- Newsletter sign-up: Cloudflare Pages Functions in `functions/` (`/api/subscribe`, `/api/unsubscribe`) with a D1
  database bound to the Pages project as **`DB`** (table `subscribers`, created on first use). Stored: email,
  language, consent time, notice version, source. No IP. Unsubscribe deletes the row. Without the binding the API
  answers 503 `not_configured` and the form says sign-up is not open yet.
  D1 binding `DB` connected and tested live on 2026-11-14 (subscribe, re-subscribe, unsubscribe; test rows deleted).
  Bindings only reach new deployments: after changing a binding, push (or retry the deployment) before testing.
- PDPA privacy notice at `#privacy` (EN/BM). `CONTACT` in `site/index.html` is empty until the user gives a contact
  address; bump `CONSENT_VERSION` in `functions/_lib.js` and the notice date whenever the notice changes.

## Spotlight design (style A, 2026-11-14)
- `pl-render` now uses the website identity: Geist font (OFL, `assets/fonts/Geist-*.ttf`), ink #0B0B0F, lime #D4F542,
  violet #9466FF. Spotlight PDF length follows the content (3–6 pages): story, what they did + what your firm can try,
  the numbers, frontier, all moves and sources. Social cards and the newsletter email use the same palette.
- Content files may carry `short_headline` (plain human headline, EN ≤ 16 words, BM ≤ 13); the data headline becomes the deck.
  Used for Dutch Lady Content_v9 / BM_v6 and Farm Fresh Content_v10 / BM_v10.
- Plain words everywhere (site and spotlights): the measure is "Distance to Frontier" / BM "Jarak ke Aras Termaju"; the level is
  "frontier" / "aras termaju" (user decision 2026-11-15: never "benchmark", "penanda aras" or "sempadan"); peers = "similar companies" /
  "syarikat sejenis"; peer median = "typical similar company" / "biasa bagi syarikat sejenis"; firm/SME = "business" / "perniagaan (kecil)";
  analyst proxy = "our own estimate" / "anggaran kami". Specialist method notes may keep "90th percentile".
- The Style Guide v1.12 on Drive still describes Lora/Inter and teal: update it there, then copy it here.

## Reader tools (2026-11-15)
- Nav: Home · Stories · Ideas library · Distance to Frontier (`#frontier`; old `#benchmark` links still work) · How we check.
- `#frontier`: dairy group list (alphabetical, own share only, "not a ranking"), then the Phase 1 group chart, FY2026 note and phases.
  Group companies by sector here once a second sector is added.
- Ideas library: one filterable list of every initiative (company, problem, evidence, search) as form rows. A sector filter
  comes when a second sector is added. "Find ideas" matcher removed (user, 2026-11-15).
- Filter rows use `frow` + `fsel` (label left, dropdown right).
- Story cards: no "Reviewed · PDF" chip (downloads stay on the story page); compact cards on phones; a company may set
  `cardStat` to choose the card figure (Dutch Lady: value added per employee, user request 2026-11-15).
- Removed at the user's request (2026-11-15): the printable 30-day plan, **Ask Productivity Lens** (no `/api/ask`,
  no `kb.json`, no Workers AI binding needed), **Check your business** and the home "Tools" strip.
  Privacy notice back to newsletter only (`CONSENT_VERSION` 2026-11-15-3).

## Method documents (copied from Drive 07_Templates)
- `docs/Productivity_Lens_Playbook_v1.12.md` – the full method. Read it before any run.
- `docs/00_Project_Commands_and_Rules_v1.12.md` – commands (PREP, ANALYSE, FULL, PRODUCE, RUN …) and rules.
- `docs/Productivity_Lens_Style_Guide_v1.12.md` – wording, colours, fonts.
- `templates/*.csv` – column layouts for DataSheet, DTF, Sector Frontier, Ledger, Rules, Review.
- `scripts/pl_prepare_reports.py` – compresses/splits oversize report PDFs and writes text sidecars.
If Drive has a newer version than the repo, the Drive copy wins; update the repo copy.

## Google Drive (working data – stays in Drive, not in this public repo)
Folder "Productivity Lens" (Drive connector):
- `01_Register/` – live Ledger, Rules, Review, ImprovementLog (Google Sheet "Productivity_Lens_Templates_old.")
- `02_Reports/` – company reports (+ `_Inbox`, `_Oversize_Originals`)
- `03_Working/` – one folder per company (`[Code]_[Name]`); a second `03_Working` holds sector frontier / peer panel files
- `04_Spotlights/` – spotlight PDFs (EN/BM, `_vN` = later version), `Snapshots/`, `Newsletter/` HTML
- `05_Editions/`, `06_Distribution/`, `07_Templates/`
Spotlights are still **Draft** in the Review sheet; the website carries the user's own banner "Prototype. Draft content, not yet reviewed". Do not remove that banner or add new company content to `site/` unless the user asks.
The site is also `noindex` (meta tag in `site/index.html`, Sitemap line commented out in `site/robots.txt`), chosen by the user on 2 Dec 2026 to keep drafts out of Google. Remove both only when the user says the spotlights are reviewed and ready to go public.

## Cloudflare Pages (connected 2026-11-14)
- Live site: https://productivitylens.pages.dev/ – Cloudflare Pages project `productivitylens`, connected to this
  repo: every push to `main` deploys `site/` automatically (no build command, output directory `site`).
- Check a deploy: GitHub check run "Cloudflare Pages" on the pushed commit
  (`curl https://api.github.com/repos/zamilisaac/productivity-lens/commits/<sha>/check-runs`), then compare
  `curl https://productivitylens.pages.dev/` with `site/index.html`.
- Keep the repo root free of `requirements.txt` / `package.json`: Pages would try to install them and the build fails.

<!-- post-compact-recovery-start -->
## Session Recovery (auto-generated by context-recovery hook)

**Branch:** main

**Recent commits:**
- 8239ea0 Distance to Frontier page: remove Check your business; remove home Tools strip
- 10a2c9a Ideas library: remove the Find ideas matcher; keep the searchable initiative list
- 8eb491d Stories: drop Reviewed·PDF chip, compact cards on phones, Dutch Lady card shows value added; Ideas library filters as label + dropdown rows
- f86d4be Remove 30-day plan and Ask; Ideas library problem filters as dropdowns
- 7063699 Distance to Frontier / Jarak ke Aras Termaju everywhere (site, spotlights, Ask passages)

**Project reminders:**
- Verify the file content before claiming an edit is done
- Run tests before declaring task complete
- Re-read CLAUDE.md if you're unsure of project conventions

**Hook generated:** 2026-11-23 07:16:28 UTC
<!-- post-compact-recovery-end -->

## Weekly News and Data Watch (2026-12-02)
- The user wants the site to grow into a global productivity hub (global audience, EN first, BM toggle), with Productivity Lens
  as one tool inside it. Hub name is a placeholder (`BRAND` in `scripts/build_hub.py`) until the user picks one.
- Content lives in `content/hub/news/<YYYY-wNN>.json` (5 items: tag, title, summary, why, source, url, optional `lens` link) and
  `content/hub/data-watch/<YYYY-MM>.json` (official releases with figures, `coming`, `also`). Run `python scripts/build_hub.py`
  to write `site/news/` and `site/data-watch/` (static pages with real URLs, `noindex` like the rest of the site).
- Rules: summaries in our own words, never copied; every item links its source; figures exactly as the source publishes them;
  flag vendor-paid studies; Data Watch is official statistics only (OECD, ILO, APO, national statistics offices, World Bank, MPC).
- Main site links: `HUBNAV` (header, menu, footer) and the prerender links in `site/index.html`.
