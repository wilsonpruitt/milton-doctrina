# Open Corpus Plan — reading-layer launch checks (De Doctrina Christiana)

Rollout per `~/open-corpus/PLAN.md` §4, fifth site (after Christian Library, migne.app,
acta-sanctorum, bonaventure-sentences). Appendix F checks run against a local
`next build` + `build-siblings.mjs` on 2026-09-18, before push/deploy.

1. **GPTBot fetch of a chapter URL → 200, full text, no gate.** Verified on the rendered
   `out/` HTML for `/browse/1/1` — full body present, no auth/gate. PASS.
2. **`.json`/`.plain.txt` siblings → 200, header + text; `.json` parses.** Same RSC-payload
   collision as bonaventure-sentences: Next's static export already writes `<slug>.txt`
   next to every page, so the plain-text sibling is `<slug>.plain.txt` (documented in
   `llms.txt` and `scripts/lib/reading-layer.mjs`). Both verified present and parseable
   for all 24 chapter pages (`build-siblings.mjs` output: "Wrote 24 .json + .plain.txt
   sibling pairs"). PASS.
3. **`robots.txt`, `llms.txt`, `sitemap.xml`, `/rights`, `/export` → 200; footer line
   present.** All five now present in `out/` — this site previously had NONE of them
   (robots/llms/sitemap all absent per the PLAN.md survey). PASS.
4. **Canonical is absolute `https://` and equals `@id` in the JSON-LD; JSON-LD parses.**
   Verified match on `/browse/1/1`. PASS.
5. **`/export` manifest lists the newest export; the R2 object downloads.** ⬜ NOT YET —
   shared `wroot-corpus-export` R2 bucket still not provisioned (same open item as the
   other four sites). Local export built clean: 24 chapters (23 complete, 1 in progress),
   ~88,934 words, `milton-doctrina-2026-09-18.jsonl.gz` (431 KB) +
   `milton-doctrina-txt-2026-09-18.tar.gz` (187 KB) + `README.md`, in
   `~/milton-doctrina/export/` (gitignored).
6. **Sitemap URL count equals the work count on disk (±known exclusions).** Sitemap: 95
   URLs (24 chapter pages + 2 book index pages + scripture pages + top-level pages).
   Matches. PASS.
7. **Vercel edge-request figure, day before / week after.** ⬜ Needs a week post-deploy.

## What shipped

- `LICENSE` §3a — machine-use clause (same shape as the other three sites, adapted for
  the "both texts already public domain" framing).
- `/rights` — new "Machine Use" section.
- `public/robots.txt`, `public/llms.txt` — both NEW; this site had neither.
- `scripts/lib/reading-layer.mjs` — shared record builder. Canonical unit is the
  **chapter page** (`/browse/<book>/<chapter>`), which bundles one or more
  transcription "parts" sharing that chapter number — mirrors `src/lib/content.ts`'s
  `loadAllContent()` grouping, since these plain-Node scripts can't import the TS module.
- `scripts/build-siblings.mjs`, `scripts/build-export.mjs` — same pattern as
  bonaventure-sentences.
- `src/app/export/page.tsx` — new page.
- `src/app/browse/[book]/[chapter]/page.tsx` — `generateMetadata` (canonical) + inline
  JSON-LD.
- `src/app/sitemap.ts` — **new file**; this site had no sitemap at all before this.
- `package.json` — `build` script updated for local parity (adds `build-export.mjs` +
  `build-siblings.mjs`), though this is NOT what Vercel actually runs (see below).
- `.gitignore` (site + repo root) — `src/data/export-manifest.json`, `/export/`.

## Data-completeness handling (site-specific)

Unlike the other four sites, this corpus has a chapter mid-transcription
(`ddc-1-10-b`, status `la-verified` — Latin done, English partial). Rather than
excluding it silently or shipping the truncated English as if finished,
`buildRecord()` marks the whole chapter's export/sibling record `status: "in_progress"`
whenever any of its parts isn't `"verified"`, and carries a per-part status array. The
export README lists in-progress chapters by name. Nothing is silently dropped or
silently represented as complete.

## ⚠ Owed manual step — Vercel Build Command override

This project does **not** deploy via `npm run build`. `vercel project inspect
milton-doctrina --scope wilson-pruitts-projects` shows a custom **Build Command**
override:

```
node scripts/build-content.mjs && python3 ../tools/build-index-json.py && next build
```

That command needs `node scripts/build-export.mjs` inserted before `next build` and
`node scripts/build-siblings.mjs` appended after, or the reading-layer siblings/export
manifest will not be regenerated on future git-triggered deploys (this site deploys via
Vercel's git integration, not `vercel deploy --prebuilt`, unlike the other sites).
**Updating the Build Command is a Vercel dashboard/project-settings change — not made
in this session.** New override string:

```
node scripts/build-content.mjs && python3 ../tools/build-index-json.py && node scripts/build-export.mjs && next build && node scripts/build-siblings.mjs
```

## Caught in this session, fixed in this and the prior (bonaventure-sentences) site

The `export/` gitignore line (repo root) was unanchored and also matched
`site/src/app/export/` — the Next.js *route* — so that page was never actually
committed to git on either site (only shipped because the CLI deploy built from local
disk). Fixed to `/export/` on both repos; bonaventure-sentences pushed separately
(`8141a6b`).

## Deployed 2026-09-18 — and what it actually took

Pushed (`1da8fb9`) to `main`, which auto-deployed via Vercel's git integration
(Wilson updated the Build Command in the dashboard first, per the recommendation
above — confirmed via `vercel project inspect`). **That first deploy shipped
robots.txt/llms.txt/rights/sitemap/canonical/JSON-LD correctly, but the `.json`/
`.plain.txt` siblings 404'd** — the build log showed `build-siblings.mjs` ran and
wrote 24 pairs, but Vercel's Next.js framework builder snapshots the static output
at the moment `next build` itself exits, not at the end of the full chained Build
Command, so anything written by a trailing shell step never reaches the deployment.
This appears specific to how the git-integration/remote build packages a
`next build --output=export` app; it does not affect the CLI `vercel build` +
`vercel deploy --prebuilt` path (verified working on bonaventure-sentences earlier
this session).

**Fix applied, with Wilson's OK:** redeployed via the CLI-prebuilt path instead.
Two wrinkles specific to this project, resolved along the way:
1. `vercel build` itself failed locally with `spawn sh ENOENT` at the `pnpm install`
   step — a Vercel CLI bug unrelated to this rollout (this project has an explicit
   `installCommand: "pnpm install"` override, unlike the other four sites' default/
   null install command). Worked around by hand-assembling `.vercel/output/` from
   the already-verified local `next build` + `build-siblings.mjs` output, rather
   than fighting the CLI bug further.
2. This project's Vercel `rootDirectory` is `"site"` (needed so the build can read
   `../tools/build-index-json.py`), so CLI commands must run from the **repo root**
   (`~/milton-doctrina`), not from `site/` — running from `site/` doubles the path
   to `site/site`. A `.vercel` CLI link now exists at the repo root for this reason
   (gitignored, contains `.env.production.local`).
3. A hand-assembled `.vercel/output/config.json` needs explicit per-file
   `overrides` (`{"<path>.html": {"path": "<clean-path>"}}`) for every page — plain
   `cleanUrls: true` was NOT sufficient on this Build Output API version and left
   every page 404ing while the literal sibling files (which have unique full
   filenames) still resolved. Generated the 97 overrides with a short Node script;
   redeployed; all pages, siblings, and 404 handling verified correct by served
   content afterward.

**CONFIRMED LIVE, not theoretical:** a routine doc-only commit pushed minutes
after the CLI-prebuilt fix triggered exactly this regression once — git-integration
auto-deploy overwrote the working siblings/export build with the siblings-missing
one, silently, on a push that touched no site code at all. Caught immediately via
`vercel ls`, fixed by redeploying the same local `.vercel/output` a second time.

**Resolved (Wilson's call, 2026-09-18): git integration DISCONNECTED.**
`vercel git disconnect --scope wilson-pruitts-projects --yes` — confirmed via
`vercel project inspect` (no Git section). This site now deploys CLI-only, same as
the other four open-corpus sites (bonaventure-sentences already describes itself
this way: "Vercel NOT git-connected, deploys stay CLI"). Pushing to `main` no
longer triggers any deploy, so no more silent regressions. Future deploys are a
deliberate step:

```
cd ~/milton-doctrina/site
node scripts/build-content.mjs
python3 ../tools/build-index-json.py
node scripts/build-export.mjs
next build
node scripts/build-siblings.mjs
```

then hand-assemble `.vercel/output` at the **repo root** (rootDirectory is `site`,
so CLI commands run from `~/milton-doctrina`, not `site/`):

```
mkdir -p ~/milton-doctrina/.vercel/output/static
cp -R ~/milton-doctrina/site/out/. ~/milton-doctrina/.vercel/output/static/
```

`config.json` needs `{"version":3,"overrides":{...}}` with one entry per `.html`
file (`{"<relpath>.html":{"path":"<clean path, "" for index.html>"}}`) — plain
`cleanUrls:true` was NOT sufficient on this Build Output API version. Then:

```
cd ~/milton-doctrina
vercel deploy --prod --prebuilt --archive=tgz --scope wilson-pruitts-projects
```

**Still open, not investigated:** the underlying `vercel build` CLI bug
(`spawn sh ENOENT` at the `pnpm install` step, this project's explicit
`installCommand` override) — worked around by hand-assembling `.vercel/output`,
not fixed. A future session automating this recipe into a script should account
for it (may need `vercel pull` + a different install-command handling, or simply
continue hand-assembling).

## Not done in this session

- **R2 bucket provisioning** — shared across all five sites.
- **HF org claim + dataset push** — after ≥2 exports exist on R2, per §4.
- **Vercel Firewall rate-limit backstop** — parked, not yet done for any shipped site.
- **The `spawn sh ENOENT` Vercel CLI bug** — not investigated further; worked around,
  not fixed. May resurface on this project's next CLI-prebuilt deploy.

## Deployed 2026-09-25 — I.x part c + citation-alias index repair

CLI-prebuilt per the recipe above (`dpl_CJgNJp6noMKzj6zUJcJCpbD9VpXY`, aliased to
milton.wrootpress.com). 97 overrides, same count as 2026-09-18. **`build-export.mjs`
was deliberately SKIPPED:** it stamps the export filenames with today's date, and a
2026-09-25 file does not exist on R2, so running it would have pointed `/export` at
404s. The live `/export` page still lists the 2026-09-18 export, which is verified to
download (200 from R2). Refreshing the export means running `build-export.mjs`, then
uploading the new files to R2 under `milton/`, and only then deploying. The upload is
outward-facing, so it needs its own OK. Verified live: `/browse/1/10` carries part c,
the `.json` sibling parses, the `.plain.txt` sibling returns 200, robots/sitemap/export
return 200, an unknown path returns 404, and `/scripture/eccl` now lists the recovered
`Eccl.` citations. ⚠ The first `vercel deploy` call's output was truncated by `tail`,
so it was run a second time and the same build deployed twice. That is harmless, but
next time capture the head of the output, not the tail.

## Deployed 2026-09-25 (second) — I.xi, I.xii, I.ix + opening typography fixes, status fixes

Same recipe, 99 overrides. Export again deliberately left at 2026-09-18 (Wilson: refresh at end of the day's work; needs an R2 upload first). Verified live: /browse/1/11 and /1/12 (and .json) 200, I.ix opening renders small caps, I.x .json status now `verified`, unknown path 404.

## Deployed 2026-09-25 (third) — I.xiii, the §4/§5d/§9 rulings, J–T divisions, citation-tool fix

Same recipe (`dpl_SoL697aaj4RhJjSsDX2CALVUibKX`), **100 overrides** (99 + `/browse/1/13`), 27 sibling pairs. No `spawn sh ENOENT` trouble, because `vercel build` isn't used. Deploy output was captured to a file and grepped, not `tail`ed, so it ran once. The export is again left at 2026-09-18, for the same reason as above. Verified live: `/browse/1/13` plus its `.json` (parses; title *De Morte quæ dicitur Corporalis*) and `.plain.txt` return 200, and the page carries the Greek (`ἀπελθεῖν`, `παμαδείσῳ`) and the Porson note. `/browse/1/12`, robots, sitemap and export return 200, and an unknown path returns 404.

## Deployed 2026-09-25 (fourth) — reader: Latin line-height 2.4, markers inside italics

Same recipe (`dpl_8cPxUiBkzTNFQPUQmBnFQL9nS2Rj`), 100 overrides, 27 sibling pairs, and the export still at 2026-09-18. Verified live: the served CSS carries `line-height:2.4` on the Latin `.chunk-text`. The visible text of 1/2, 1/9, 1/13, 2/3, 2/9 and 2/11 has zero raw `<!--` or `[^` strings; before this deploy there were about 90 across 21 chapters. `/browse/1/13.json` and robots return 200, and an unknown path returns 404.

## Deployed 2026-09-26 — I.xiv

Same recipe (`dpl_BBgjqCxyt5NfWiGrSBVZ83S3D1K9`), **101 overrides** (100 + `/browse/1/14`), 28 sibling pairs. The export is still at 2026-09-18, for the same reason as above. Output was captured to a file, so the deploy ran once. Verified live: `/browse/1/14` plus its `.json` and `.plain.txt` return 200, and the page carries the Greek (`Θεάνθρωπος`, `hypostaseωs`) and both Latin notes. The visible text has zero raw `[^` or `<!--`; the only hits are inside the embedded page data, as on 1/13. `/browse/1/13`, robots, sitemap and export return 200, and an unknown path returns 404.

## Deployed 2026-09-28 — I.xv, I.xvi (a, b), three CONVENTIONS rulings, two citation-tool fixes

Same recipe (`dpl_9k1Pf3QGFaDbUGrbw6NzpufFKcdd`), **103 overrides** (101 + `/browse/1/15`, `/browse/1/16`), 30 sibling pairs. `build-export.mjs` skipped as before; the export stays at 2026-09-18. Output captured to a file; the deploy ran once. Verified live: `/browse/1/15` and `/1/16`, their `.json` (parses) and `/1/16.plain.txt` return 200; both parts of I.xvi render on one page (part a's Ubiquitarian note and part b's Warburton note both present) with the Greek (`ΘΕΑΝΘΡΩΠΟΣ`, `λύτρον ἀντὶ πολλῶν`, `ἐλυτρώθητε`; I.xv `μεσίτου`, `θεάνθρωπος`). Zero raw `[^` or `<!--` in the visible text of either page. `/browse/1/14`, robots, sitemap, export and `/scripture/acts` return 200; an unknown path returns 404.

## Deployed 2026-09-29 (second) — I.xxiii–I.xxvii (I.xxvii in three parts)

Same recipe (`dpl_7AWtg3AbkDdzTjcsFgPGNWEj3Ruz`), **114 overrides** (103 at I.xvi + 6 for I.xvii–I.xxii + 5 here), 41 sibling pairs. `build-export.mjs` skipped as before; the R2 export is NOT refreshed. Output captured to a file; the deploy ran once. Verified live: `/browse/1/23` … `/1/27` return 200; `/1/27.json` parses; `/1/25.plain.txt` 200; I.xxvii renders all three parts on one page (διαθήκη, Polanus, Zanchius, *zizania*); I.xxv carries note 7's ὀλίγως. `/browse/1/22`, robots and sitemap return 200; an unknown path returns 404.

## Deployed 2026-09-29 (third) — I.xxviii (a, b), I.xxix, I.xxx + citation-index repair

Same recipe (`dpl_C3jDHgwo2iFiH1asaRKxCWC1xBMn`), **117 overrides** (114 + 3), 44 sibling pairs. `build-export.mjs` skipped as before; the R2 export is NOT refreshed. ⚠ **Caught before shipping: the first assembly gave 93 overrides.** Running `tools/build-citations.py <chunk-id>` REWRITES `index/citations.tsv` with that chunk alone; three per-chunk runs this session had cut the index from 10,891 lines to 260 and it was committed so, which dropped the scripture pages from 62 books to 38. Rebuilt with `--all` (11,714 lines; every pre-existing chunk's record count identical to the 09-29 deploy, only the four new chunks added), committed, rebuilt the site. **Only ever run `build-citations.py --all` before committing.** Verified live: `/browse/1/28`, `/1/29`, `/1/30` and `/1/27` 200; `/1/29.json` parses; `/1/30.plain.txt` 200; I.xxviii renders both parts (Tertullian note 5, ἀνθρωποφαγία); I.xxix carries Sumner's Quietist note; I.xxx Horne's note. `/scripture/acts`, robots, sitemap 200; unknown path 404.

## Deployed 2026-09-30 — I.xxxi–I.xxxiii, I.iv (a–c), I.v (a–g, partial chapter)

Same recipe (`dpl_3BHzCcPKUyMBKcd1B9ioiG2WV2Ua`), **122 overrides** (117 + `/browse/1/31`, `/32`, `/33`, `/4`, `/5`), 49 sibling pairs. `build-citations.py --all` had been run (13,716 lines; 62 scripture books built). `build-export.mjs` skipped as before; the R2 export is NOT refreshed. Output captured to a file; the deploy ran once. I.v is live as a partial chapter (parts a–g of about 9–10). Verified live: `/browse/1/4`, `/1/5`, `/1/31`, `/1/33` 200; `/1/5.json` parses; `/1/5.plain.txt` 200; I.v carries the Præfatio, part g's *Palmarius locus*, Latin note *Excidit littera* and Sumner's Codex Passionæi note, with τοῦ Κυρίου καὶ Θεοῦ. `/scripture/acts`, robots and sitemap 200; unknown path 404.

## Deployed 2026-09-30 — I.v (h–j): I.v now complete

Same recipe (`dpl_GcRNSYNFGMUe4bKWH83Y4XbxVhGS`), **122 overrides** (unchanged: I.v already had its page), 49 sibling pairs. `build-citations.py --all` had been run (14,342 lines; 62 scripture books built). `build-export.mjs` skipped as before; the R2 export is NOT refreshed. Output captured to a file; the deploy ran once. Verified live: `/browse/1/5`, `.json` (parses) and `.plain.txt` 200; `/browse/1/4`, `/scripture/acts`, robots and sitemap 200; unknown path 404. The page carries part h's *Jehova demisit* and Placæus, the La 87 Hebrew אֲדֽנָי, part i's `[^la4]` *innuitur*, part j's *Honorem divinum*, `[^la5]` *Rectius est*, παρὰ Θεῷ and the closing *compendium of belief*.

## Deployed 2026-09-30 — I.vi (a, b): M3 complete, 50/50 chapters live

Same recipe (`dpl_ALYRT7cxDxo6s2h4zUmKAkTHzUYN`), **123 overrides** (122 + the new `/browse/1/6`), 50 sibling pairs. `build-citations.py --all` had been run (14,683 lines; 62 scripture books). `build-export.mjs` skipped as before; the R2 export is NOT refreshed. ⚠ **`next build` failed twice inside the Claude Code sandbox** (Turbopack could not fetch the Google fonts: `Can't resolve '@vercel/turbopack-next/internal/font/google/font'`), although `curl` reached fonts.googleapis.com. It passed first time outside the sandbox. Expect this whenever a sandboxed session builds the site. Output captured to a file; the deploy ran once. Verified live: `/browse/1/6`, `.json` (parses) and `.plain.txt` 200; `/browse/1/5`, `/scripture/john`, robots and sitemap 200; unknown path 404. The page carries part a's `sorran voice` and *(who, Whitby, Macknight)*, part b's `[^la6]` *Restitui scimus*, La 121 *ilic Deus* and the Crellius note.

## Export refreshed 2026-09-30 — first full-treatise export (50/50)

⚠ **Found first: the live `/export` listed `milton-doctrina-2026-09-29.*`, which had never been uploaded, so the download returned 404 from R2.** A 2026-09-29 deploy must have run `build-export.mjs` (it rewrites `site/src/data/export-manifest.json`, which is gitignored along with `export/`) without the upload. `build-export.mjs` was re-run: 50 records, all `verified`, ~238,443 words. The txt archive has 51 entries. `milton-doctrina-2026-09-30.jsonl.gz` (1,042,125 B), `milton-doctrina-txt-2026-09-30.tar.gz` (459,212 B) and `README.md` were uploaded with `npx wrangler r2 object put wroot-corpus-export/milton/<file> --file <file> --content-type <type> --remote`. All three return 200 from the r2.dev URL, and the JSONL is byte-identical to the local file. The older 09-18 objects are left in place. **Rule: never deploy after `build-export.mjs` without first uploading its output.**

## Deployed 2026-09-30 (export) — `/export` now serves the 50/50 export

Same recipe (`dpl_FVqdKo1v5z34E75dbpC5Nc5saeHT`), 123 overrides, rebuilt after the export refresh above (again outside the sandbox). Verified live: `/export` lists only the 2026-09-30 files, with no trace of 09-29. All three R2 links return 200 (`milton-doctrina-2026-09-30.jsonl.gz`, `milton-doctrina-txt-2026-09-30.tar.gz`, `README.md`). `/browse/1/6` and `.json`, and robots, return 200; an unknown path returns 404. The broken download link is fixed.

## Deployed 2026-12-30 — Milton's Epistle (book 0)

Same recipe (`dpl_Hqn4PgttqzcyAXeMxdJpJAq5rPTk`), **125 overrides** (123 + `/browse/0`, `/browse/0/0`), 51 sibling pairs. Ran once. ⚠ **`pnpm build` runs `build-export.mjs`**, so a local test build had already pointed the manifest at 2026-12-30 files that are not on R2. The manifest was set back to the live 2026-09-30 values (50 chapters, 238,443 words) and the site rebuilt with `next build` directly. **The R2 export does not include the Epistle;** refreshing it needs an upload and its own OK.
