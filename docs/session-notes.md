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

## 2026-11-13 — Windows full-parity legal approval draft (Codex)
- Scope: revise only the unpublished Windows Terms, Privacy and Support copy; no package, backend, download link or live branch change.
- Changed: proposed Terms version 8 and matching Privacy/Support text now describe Windows Stripe digital commerce, shared entitlements and supplier-confirmed physical cancellation requests.
- Evidence: generated pages, copy-source trace and exact changed-copy assertions will be validated before handoff.
- Status: DRAFT — Bennett approval required; the disabled Windows button and `origin/gh-pages` remain unchanged.
- Next: Bennett approves or edits the exact draft; then mirror the approved legal bytes into the final Windows candidate and bind their hashes to release evidence.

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

## 2026-11-13 — Windows terminal legal/support release slice (Codex)
- Scope: complete only the Windows direct-download Terms, Privacy, Support and prerequisite copy; do not alter Mac/iOS legal sources or enable an unverified download.
- Changed: added direct signed-MSIX/update wording, conditional Stripe offers, Windows 11 24H2/WebView2/Visual C++ requirements, browser-return sign-in help, redacted diagnostics, and separate session/uninstall/local/cloud/billing removal steps.
- Evidence: generated-site rebuild, Python compile with isolated bytecode cache, focused legal/support assertions, internal-link resolution and `git diff --check` pass; the empty release configuration still generates no `/download/windows` page.
- Status: source is complete but unpublished; exact source hashes are recorded in the SDS coordinator receipt and the public Windows badge remains fail-closed.
- Next: mirror the exact approved legal bytes into the release candidate, qualify signed x64 and ARM64 MSIX files, insert their immutable Azure URLs/hashes, rebuild and publish only after public-byte readback passes.

## 2026-11-13 — Windows terminal copy independent-review repair (Codex)
- Scope: repair only the customer-facing inaccuracies found by independent re-review; keep the release route unpublished.
- Changed: normal sign-in is now email and password, codes are limited to verification/MFA/reset, and the Visual C++ prerequisite must match the x64 or ARM64 package architecture.
- Evidence: generated-site rebuild, isolated Python compile, corrected-copy assertions and `git diff --check` pass; Terms and Privacy source hashes remain unchanged.
- Status: corrected Support source hash is recorded in the follow-up coordination receipt; the download route remains absent with blank artifact inputs.
- Next: independently re-review the corrected candidate UI/support tip, then bind exact website hashes in package evidence before the signed-artifact gate.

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

## 2026-11-21 — Windows download website reconciliation (Codex)
- Reconciled the Windows website branch with GitHub `main` at `547d666` and preserved both handoff histories.
- Matched configured Windows package URLs to the versioned, architecture-specific filenames emitted by the SDS signer.
- Rebuilt the site and verified the pinned Terms and Privacy, upstream SDS images, and Apple download link.
- Offline checks rejected partial inputs, wrong names, and mismatched bytes. Both valid fixture hashes generated the chooser, and clearing the inputs removed it.
- The download is disabled. The website can be activated after both native installers pass verification and their canonical hosted URLs and hashes are available.

## 2026-12-04 — Windows 1.1.4.0 website release
- Pinned the separate x64 and ARM64 packages to their immutable Azure URLs and signed SHA-256 values.
- Downloaded and hashed both public packages successfully before generating the chooser.
- Published the SDS page, Windows chooser, and Windows Terms and Privacy on GitHub Pages at `5c86fb0`.
- Verified the live site serves the two matching download links and still links to the Mac App Store.
- The SDS page is https://mwacoustic.com/software and the Windows chooser is https://mwacoustic.com/download/windows.
