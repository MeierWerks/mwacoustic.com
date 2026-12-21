# Session notes

## 2026-09-14 (afternoon)
- SDS hero: left scrim gradient, drop shadow on the SDS mark, text-shadow on the headline (home + software).
- Neo trio: Neo One = hero-full render; Neo Two/Three = procedural sheet-draped silhouettes of the Neo One outline (scratch script cover.py; seeds 11/23, scales .64/.92).
- Header mark = delivered acoustics file in the delivered green, clear centre. Awaiting Bennett screenshot to confirm the logo version.
- Artifact ec83d0cc v3 republished. Not deployed.
- Next: Bennett review; then domain/hosting for mwacoustic.com.

## 2026-09-15 (Claude)
- Favicon set regenerated from the green division tile (?v=2 hrefs); stale red tile-acoustics.svg removed.
- WRKS lockups → "Powered by" + WRKS logo (.poweredby); Specs lead = new caption.
- Parent site: partner marks (incl. official Inception badge), Technology rewrite, product click-through links, USAF additive photo, WRKS strip.
- Live on Pages (gh-pages = main f09045d); artifact ec83d0cc v17. Checklist in docs/CHECKLIST.md fully ticked.
- Next: Bennett to review the Technology wording and drop the Inception badge from the member portal on the Desktop if he wants that copy.

## 2026-09-17 — discoverability foundation (analytics + SEO + page weight)
- Added a measurement layer to build.py: MEASURE dict (ga4/meta_pixel/gsc_verify/bing_verify), GA4 + Meta Pixel emitters that stay silent while IDs are empty, and one delegated listener firing app_store_click / AppStoreClick on any apps.apple.com link.
- SEO: per-page meta descriptions reused verbatim from approved copy constants (invariant 1 held), full Open Graph + Twitter card set, JSON-LD Organization / SoftwareApplication (SDS) / Product (Neo One), generated sitemap.xml + robots.txt (both were 404), gstatic preconnect, and home page demoted to a single h1.
- Performance: 24 images to WebP (42 MB -> 3.1 MB); superseded originals moved to assets-src/ outside site/. Published folder 48 MB -> 11 MB. Verified zero broken refs, all pages build, home + software render correctly.
- OPEN, needs Bennett: four account IDs (GSC, GA4, Bing, Meta Pixel); approval of search-first page titles; decision on whether to add content pages (comparison / Mac / crossover guide) — all §3 of docs/DISCOVERABILITY-2026-09-17.md.
- NOT deployed (invariant 5, publishing human-gated). Working tree left dirty for review.

## 2026-09-17 — logo audit against MeierWerks Company Assets (Bennett's iCloud kit)
- Compared all 10 site marks against the official kit. Seven identical (MW circle, wordmark, SDS, Neo One, MetaGraph, MW ACOUSTICS text, WRKS-as-colour-variant). No systemic "old logo" problem.
- ONE real difference: site tile-acoustics-green.svg is DARK GREEN; the official MW-Acoustics web asset (Aug 31 2026) is CINNABAR, and Brand Guide WE02 assigns cinnabar to Acoustics.
- DECISION (Bennett, 2026-09-17, chat): KEEP THE GREEN TILE — what is live on the site stands. The official company-assets file is the one that is out of date; flag to Louise/Diane for a refreshed export. Do not "fix" this to cinnabar in future sessions.
- Two cosmetic variants noted, left alone: the site uses the stamp WITHOUT the MeierWerks lockup (footer carries the wordmark separately), and rebuilds "POWERED BY" + coloured WRKS rather than using the official single "POWERED BY WRKS" lockup.
- Official PDFs were converted to clean SVGs in /tmp/official-svg during the audit if a future session wants kit-traceable marks; nothing in the repo was changed.

## 2026-09-29 — legal-traps fixes (Claude)
- Web fonts SELF-HOSTED (site/assets/fonts, OFL latin subsets); no page requests fonts.googleapis/gstatic anymore (GDPR, LG München 3 O 17493/20).
- GA4 (+ Meta Pixel on mwacoustic) now OPT-IN: nothing third-party loads before Accept; Decline wipes _ga/_gid/_fbp; GPC blocks the Pixel; footer "Cookie choices" reopens. noscript pixel removed (it fired without consent).
- mwacoustic only: /orders portal serves supabase-js 2.116.0 from assets/portal (vendored, SRI unchanged) and fonts locally; CSP tightened to 'self'. Privacy §14 added (website/cookies/analytics).
- Verified in a local browser: 0 external requests before consent; Accept loads gtag+fbevents; Decline clears cookies; portal loads with no CSP errors.
- NOT PUBLISHED: gh-pages subtree push is human-gated (invariant 5).

## 2026-11-11 — SDS return pages (Claude, branch claude/sds-return-pages-20261111)
- Three static pages added via build.py RETURN_PAGES: site/sds/purchase-complete.html, purchase-cancelled.html, billing-return.html (Stripe Checkout / billing-portal return targets for SDS on Windows and Mac).
- Same shell() header/footer/consent notice as every page; noindex, no canonical, not in sitemap/NAV/footer; no script reads the URL. Asset paths root-absolute because the pages sit one folder down.
- Verified from a local build in a worktree on MW-10 TB: HTML well-formed, titles set, all 36 links/assets per page resolve to built files, sitemap still 9 URLs.
- Copy is new functional text, logged in COPY-SOURCES.md as pending Bennett's approval (invariant 1).
- NOT PUBLISHED, not merged to main, not pushed: gh-pages subtree push is human-gated (invariant 5).

## 2026-11-13 — Windows full-parity correction (Codex)
- Bennett superseded the free/sign-in-only launch assumption: Windows must ship with Mac-equivalent account, physical and digital commerce, entitlements, fulfillment/refunds and authenticated signed updates.
- Removed the unpublished free-only / paid-unavailable claims while retaining the blue Apple badge, Apple alignment fix and disabled red Windows control.
- The Windows disclosure and legal links now stay absent until an approved full-parity download URL exists.
- The eventual button must target the stable ARM64 `.appinstaller` feed, not an immutable raw MSIX; x64 remains a separate acceptance gate.
- `origin/gh-pages` remains unchanged; no Windows package or corrected draft was published.
- Next: audit the exact candidate and payment/update acceptance, then add final approved copy only after those gates pass.

## 2026-11-12 — Windows download and legal draft (Codex)
- Scope: prepare an unpublished Windows download UI plus Terms, Privacy and Support wording; do not publish or enable Windows paid checkout.
- Changed: blue Apple badge, disabled red Windows badge below it, corrected glyph alignment/clipping, ARM64 compatibility text and conditional Windows/Stripe legal language.
- Evidence: `python3 build.py`, Python compilation, `git diff --check`, focused HTML assertions and local HTTP 200 checks passed; browser screenshot tooling was unavailable.
- Status: source and generated pages are complete as a review draft; the Windows control deliberately has no link and legal pages carry a draft-approval marker.
- Next: Bennett/counsel approves copy; after a verified signed MSIX receipt, insert its public URL, revalidate, then publish through the human-gated release process.

## 2026-11-12 — Windows-specific legal routes correction (Codex)
- Scope: preserve the disabled Windows download UI while separating Windows legal documents from the established combined Terms and Privacy pages.
- Changed: restored combined legal sources byte-for-byte to `cc46df4`; added `/terms/windows` and `/privacy/windows` from SDS commit `e8a2895`; added the approved launch disclosure and both Windows legal links below every Windows control.
- Evidence: source `cmp` checks, SHA-256 checks, generated-text parity assertions, Python compilation, `git diff --check`, fail-closed assertions and six local HTTP 200 checks passed.
- Status: unpublished review source is complete; Windows Terms hash `ac0803b…d501`, Windows Privacy hash `0b68ba5…fad2a2`; Support remains conditional and visibly marked as a draft.
- Next: retain the empty Windows URL until signed-package verification, then set the immutable URL, re-run the same checks and publish only through the human-gated release process.
## 2026-11-16 — SDS image refresh (Claude)
- Software hero → new multi-cell front render (sds-workshop-render-v3.webp, top-anchored crop).
- Workshop slot in laptop + carousel → rear Workshop shot (workspaces/workshop-v2.webp).
- Originals kept in assets-src/img/sds/*-20261116.webp. Old files left in place, unreferenced.
- Not published; more images from Bennett pending.
- Follow-up: bookshelf build tile → horn + crossover render (builds/build-horn-crossover.webp, UI cropped out); old build-bookshelf.jpg unreferenced.
- Follow-up: multi-cell build tile → walnut multi-cell render (builds/build-multicell-walnut.webp); old build-horn.jpg unreferenced.
- Follow-up: transmission-line tower tile → horn bookshelf rear render, padded to 4:3 by extending its background (builds/build-horn-bookshelf-rear.webp); old build-tl-tower.jpg unreferenced.
- Follow-up: cherry tower tile → three-way tower render (builds/build-three-way-tower.webp); old build-cherry-tower.jpg unreferenced. All four build tiles now new.
- Fix: hero had the app parts-list overlay faintly visible on narrow screens; painted out with floor tone.

2026-12-21 Order dashboard two-step sign-in (Claude)
supplier-portal has required a verified authenticator (AAL2) since 2026-11-25; the page had no screens for it, so every sign-in read "no dashboard access".
portal/orders.{html,css,js}: added view-mfa-setup and view-mfa-verify (TOTP enrol + challenge), mock-mode coverage; site/ copies updated verbatim.
Published to gh-pages (portal files only) at Bennett's request. Backend reorder + monitor checks are in the SDS repo.
Any branch that publishes site/ MUST carry this portal/ or the dashboard locks everyone out again (ops monitor check site:order_dashboard alerts).
