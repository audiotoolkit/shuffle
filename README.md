# WordNest V9 | GitHub + Netlify

A lightweight, static English word finder and puzzle helper. V9 focuses on fast searches, simple spelling results and mobile usability rather than dictionary definitions.

## Changes
- Removed glossary data, displayed meanings, and external dictionary result links. Kept all 112,344 source spellings and their license.
- Added homepage quick navigation, one-click example searches, compact results and clearer copying feedback.
- Made crossword pattern input prominent, improved result sorting, and added mobile scrolling to results and a jump link on word-list pages.
- Enabled indexing of 341 main pages; 35 continuation pages remain noindex. Production Netlify builds use the configured site URL or Netlify's URL environment variable to generate absolute canonicals, breadcrumb URLs and sitemap.xml. Preview and branch deploys stay noindex.
- Preserved all existing tools, 376 pages and redirect rules. No official game dictionary or claim of official game eligibility is included.

## Deploy
Upload the entire repository (not only `site/`) to GitHub. Connect it to Netlify. Build command: `python3 build.py`; publish directory: `site`. Netlify's production URL is used automatically if `config.json` has no explicit site_url. Set the real public contact email and preferred HTTPS domain when available. See LAUNCH.md.

## Local development
Run `python3 build.py`, which regenerates `site/`. The bundled prebuilt site allows crawling but has no absolute canonical/sitemap until a real URL is available. Never publish a fake hostname. Run `node src/test-engine.mjs`, `python scripts/validate-v7.py`, `python scripts/accessibility-v7.py` and `python src/test-v7-browser.py --sample` (the latter two require Playwright/Chromium and accessibility checks require lxml). Current regression reports are under `seo/`.

Word data is derived from SCOWL-based US English Hunspell data. See `licenses/SCOWL.txt`. Rare or mature spellings can remain. Familiar words are a curated subset, not an exhaustive frequency ranking. No analytics or ads are enabled. Google indexing and rankings are not guaranteed.

## V9 content update
- Replaced the shared word-list editorial copy with dataset-specific prefix, suffix, occurrence, length, and combination analysis. The page chrome and search tools intentionally remain consistent; editorial structures vary by search intent.
- Rewrote all 14 guides as standalone long-form articles, with exercises, original worked examples, contextual tool links, and selected official game-rule references. Article source drafts are in `src/guide-drafts/`; after editing a draft, run `python3 scripts/compile-guides-v9.py` and `python3 build.py`. Committed HTML fragments in `src/guides/` keep Netlify builds dependency-free.
- Removed repeated editorial FAQ boilerplate and rewrote homepage, tool and category editorial sections. Kept the actual spelling lists and tools prominent rather than padding pages for a target word count.
- Run `python3 scripts/validate-content-v9.py` for the generated content report. Exact duplication checks exclude shared site chrome and tool controls. External plagiarism certification, comprehensive human editorial review and real-domain ranking/indexing checks are not included.
- V9 production indexing is enabled. The 35 continuation pages and preview deployments remain noindex by design.
