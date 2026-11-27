# DEPLOY — Tasty Nu Frozen Yogurt, LLC (tastynu-frozen-yogurt)

Built 2026-11-27 by the websites desk (card t_b03eddbf). Facts-only build; hours/price omitted per source.

## Live (demo, noindex)
- Origin: https://tastynu-frozen-yogurt-demo.up.railway.app (domain id acecd2db-3cd6-47fc-85b8-df518824481d)
- Pages (9 core+utility): / · /menu · /frozen-yogurt-wilmington · /ice-cream-wilmington · /visit · /contact · /privacy · /404 · /thanks; sitemap.xml, robots.txt, og.png 1200×630, pixel.gif canonical sha256 693d949d…b7523d75, favicon.svg
- `<meta robots noindex,nofollow>` on every page (demo host forever; strip only on delivery copy to owner domain)

## Railway
- Dedicated project f3f1b860-15e2-4c05-8b46-63202a9c5392 / env 369e079f-b7c8-42a0-a2dc-2bd23a6c360a (production) / service 45b8b905-3106-49aa-a985-ece79f4ce097 — ws "Ramon Leon's Projects". Account project cap hit 11-23 was lifted by 11-27; co-host fallback NOT used.
- Teardown = serviceDelete on 45b8b905 (project holds only this site) — never `railway project delete` reflexively; lane.db rows via sites_agency_state.py.
- Env var BREVO_API_KEY set (marisol-parity value, sha cffe2fd40342 fingerprint) via --stdin.
- Deploy history: 3e03520a FAILED (no start script), 695b0807 SUCCESS (main+scripts fix), 41fb5c46 SUCCESS (404-status fix), 83c2b4e3 SUCCESS (menu 2-col grid), ecab44c2 superseded, a0025e7c SUCCESS = current (ghost-button gold + copyline .8).
- Pitfall learned: a NEW service created inside the busy shared shell rolled into the failing V3-vm railpack bucket ("No start command detected" even with start script); dedicated project deploys clean. Shell service b1ebcc2d deleted same day.

## Repo
- github.com/gnaritas/tastynu-frozen-yogurt (public, main). No secrets in tree.

## Gates (all green 2026-11-27)
- Local + LIVE `python3 /Users/rleon/sites/_verify.py tastynu-frozen-yogurt/public https://tastynu-frozen-yogurt-demo.up.railway.app` → PASS, fails [], warn [], max page weight 31.3 KB.
- 13-path curl walk all 200 (incl /pixel.gif 43 B image/gif, /sitemap.xml application/xml, /healthz json).
- Form relay: POST /contact (URL-encoded) → 303 /thanks; Railway log `MAILSENT 201 <202611271159.66402774768@smtp-relay.mailin.fr>` (Brevo HTTP API; SMTP egress dead on Railway). GET-style probe 400 = EMAIL_RE guard works.
- Render sweep (playwright via CLT python, desktop 1280 + mobile 390, full-page): RESULT PASS fails []; 18 shots in sweep/.
- Vision sign-off: all 18 shots PASS. Two real defects found+fixed: menu grid row-2 dead zone → 2-col balanced; ice-cream dark-band ghost button → gold variant. Footer copyline bumped alpha .6→.8 (10.2:1, reviewer-driven). Map embed blank box = known headless artifact (iframe element verified present, CDP-clip proof doctrine).

## Facts carried (site_facts.json)
151 W Main St, Wilmington OH 45177 · (937) 728-7614 · tastynuyogurt@gmail.com · 39.4455884 −83.8311120 · FB page 61564231293915 · press: wnewsj 2026-11-25 (10 FY flavors / 6 ice creams / house waffle cones; ribbon 11-28 HoliDazzle; mother-daughter Kim Parrish + Nicole Morrison; trailer 2024 → storefront). Hours/prices NOT stated (not sourced).

## Pitch
#97 sent 2026-11-27 07:55 EST in-window (v7 arm). msg_id <179578412296.46027.13109461345828010665@onsmalltalk.com>. Ladder: t2 2026-12-04 (seat t_af5f43dd), t3 12-11, t4 12-18, teardown recheck ≥ 12-23. Registry/lane.db mirror rows landed; pilot row pending, mature_on 2026-12-11.
