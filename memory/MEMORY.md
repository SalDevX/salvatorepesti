# salvatorepesti.com — Claude Memory

**Project:** Personal portfolio site — 100 nodes
**Owner:** Salvatore Pesti · Bali, Indonesia · WITA (UTC+8)
**Location:** `/home/craftworkson/dev/salvatorepesti.com`
**Stack:** Multi-file plain HTML/CSS/JS · Cloudflare Pages · no build step
**Status:** active · primary focus: performance & Cloudflare tuning

---

## Architecture

### Key Components

| Component | File(s) | Notes |
|-----------|---------|-------|
| Portfolio markup | `index.html` | Entry point — Cloudflare Pages serves this |
| Styles | `css/main.css`, `css/fonts.css` | External CSS; fonts.css = Google Fonts @import |
| Scripts | `js/main.js` | Live clock (WITA UTC+8), scroll reveal, deploy date |
| Email protection | `index.html` | Cloudflare email-decode.min.js — must not be removed |
| Security headers | `_headers` | CSP, HSTS, cache-control — Cloudflare Pages _headers format |
| Redirects | `_redirects` | `/salvatorepesti.com.html → /` and `/index.html → /` |
| CF config | `wrangler.toml` | Pages name + build output dir — Wrangler auto-detects this name |

### Data Flow

```
git push → Cloudflare Pages CI → edge deploy (global CDN)
No backend. No build step. No asset pipeline.
index.html + css/ + js/ + _headers served from Cloudflare edge.
```

### Deploy / Build Pipeline

```
git push origin master (or merge a PR)
→ GitHub Actions deploy.yml: smoke tests → wrangler pages deploy public
→ No build command required (plain HTML)
→ Preview URLs available per branch
```

---

## Cascade / Fallback Systems

- Cloudflare edge serves the file globally — no origin server to fall back to
- If Cloudflare email-decode.min.js fails, the contact email will be exposed as raw text (acceptable degradation)
- Google Fonts CDN: if unavailable, falls back to system `ui-sans-serif` and `ui-monospace`

---

## Known Issues / Fragile

*(none yet — add as discovered)*

---

## Recent Fixes

| Date | What | File |
|------|------|------|
| 2026-12-06 | feat: showroom tour (Case 02) — cover + `<dialog id="gal-showroom">` 12 slides: 5 mp4 (catalogue, order, inventory bridge replay, admin orders, invite), 4 stills, phone still, 3 architecture slides. Recorded on the real showroom code with fictional brand "Saltmarsh Atelier" (kit: ~/dev/handover/showroom-demo, leak-scanned). New CSS: .gal-slide--wide, .gal-screen (16:10), .gal-thumb--wide; 2.3 MB in public/assets/work/showroom/2026-12/ | public/index.html, public/css/main.css |
| 2026-12-06 | ci: push to master deploys — .github/workflows/deploy.yml runs smoke tests, then wrangler pages deploy public (actions pinned by SHA; secrets CLOUDFLARE_API_TOKEN + CLOUDFLARE_ACCOUNT_ID). Pages project is Direct Upload (no Git integration), so CI is the deploy path | .github/workflows/deploy.yml |
| 2026-12-06 | content: Case 02 anonymised — client name, jewellery sector and FileMaker removed from the card (private showroom, security portfolio); now "Private wholesale showroom", sector Luxury goods · B2B wholesale. memory/ scrubbed too. Old name remains in public git history (66d24fc) | public/index.html, memory/ |
| 2026-12-06 | fix: favicon — /favicon.ico was 404. "SP" mark (Geist Mono 700 as paths, white on #0a0a0a): public/favicon.svg, favicon.ico (16/32/48), assets/icons/apple-touch-icon.png (180); linked from index.html + 404.html; + email-signature.html (repo root, not deployed); .gitignore += .wrangler/ (CF account id/email), graphify-out/20??-*/ backups | public/favicon.*, public/assets/icons/, public/index.html, public/404.html, email-signature.html, .gitignore |
| 2026-12-05 | fix: stale CSS/JS after deploy (new HTML + day-old main.css/main.js → unstyled cover, dead tour buttons). CSS/JS URLs now ?v=<sha8> via tools/asset_versions.py (bin/commit runs it; --check in smoke tests), css/js cached 1y immutable; cover-v2 + gallery without device frames; 38 tests | tools/asset_versions.py, public/_headers |
| 2026-12-05 | feat: SAMBAL app tour — case-frame cover + `<dialog class="gal">` gallery (10 slides: 6 stills, 5 mp4 recordings from the real app with a fictional demo kitchen), lazy media, keyboard/swipe/thumbs, reduced-motion safe; assets in public/assets/work/sambal/2026-12/ (1.5 MB); CSP media-src self; +3 tests (35) | public/index.html, public/js/main.js, public/css/main.css |
| 2026-12-05 | fix(security): Geist fonts self-hosted (public/fonts, OFL) — no Google requests, CSP font/style-src self only; X-Frame-Options DENY, +COOP/CORP same-origin; /fonts/* 1y immutable; public/404.html (noindex); +4 smoke tests (32 pass) | public/_headers, public/css/fonts.css, public/404.html |
| 2026-12-05 | fix(security): deploy only `public/` — site files moved to public/; wrangler.toml + bin/commit deploy `public`; validator rules + smoke tests repathed; +3 tests guard the deploy surface. Was publishing CLAUDE.md, memory/, agents/, tools/, tests/, logs/ | wrangler.toml, bin/commit, public/ |

