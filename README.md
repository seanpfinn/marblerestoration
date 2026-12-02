# ABC Stone Inc. — redesign proposal

[![ABC Stone social preview: a blue polishing pad sweeps across a scratched black marble table and leaves a mirror shine, the four steps light up, and the mobile tab bar rises in](og/og-preview.gif)](og/og-video.mp4)

<sub>Social preview video, 1200×630 at 60 fps. Click for the full-quality mp4.</sub>

A single-file concept homepage for **marblerestoration.us**, the website of ABC Stone Inc., an owner-operated marble and stone restoration company based in Brooklyn, NY. Eugene A. is the founder and does every job himself. Phone (800) 347-3182, text (347) 699-6090, info@marblerestoration.us, working hours 24/7.

**Live preview:** https://marblerestoration.vercel.app/

## Concept

**Honest shine.** ABC Stone's own project write-ups are unusually candid: "The line still shows." "The patch can still show." "Edges ground smooth, not polished." Most contractors hide that part. This redesign builds the site around it.

- **Hero:** the client's own before/after of a black Nero Marquina Mangiarotti coffee table, framed like a slab. On load, a blue diamond polishing pad sweeps across it left to right and leaves the shine behind, then settles in the middle so the visitor can drag it. The headline is the site's own tagline: "From complex restoration to *simple polishing.*" The caption carries an "Honest note" tag.
- **What happened to your stone?** Eight situation tabs (cracked, dull or etched, stained, chipped, table coating, cut or drill, loose sink, floors and showers) replace the 40-link sidebar. Each one says what Eugene does, in the site's own words, gives an honest note on what to expect, links to the existing service pages, and has a "Get a price for this" button that preselects the problem in the form. The hero chips jump straight to the matching tab.
- **Recent work:** eight real projects, each with a drag-to-compare slider built from the client's side-by-side photos and an "Honest note" line from the write-up.
- **Grind · Hone · Polish · Buff (set piece, near the end):** an illustrated Carrara slab goes from etched and scratched to a mirror finish as the pad passes over it, step by step, using the four-step process from the client's own copy. It plays once when scrolled into view, then works by buttons, a range input or the keyboard, with an `aria-live` readout.

**Page order:** before/after hero → proof band → what happened? tabs → recent work → how an estimate works (Eugene's note) → reviews → stones and service area → grit ladder → FAQ → estimate form and contact.

**Carried over from the live brand:** the real ABC Stone logo (the skyline-and-blue-band mark, rebuilt as a vector from the live 110px JPEG, with the wordmark outlined in Arimo, a metric match for its Arial Bold), its exact colors sampled from the file (blue `#0161C9`, sky `#B1CCD5`, steel `#6F6F6F`), Barlow Semi Condensed from the live site for labels, and the site's own phrases ("From complex restoration to simple polishing," "all works will be done by the founder's hands," "I read every email"). The skyline-and-band mark alone becomes the tab-bar icon and the app icons.

**Type:** Spectral 600 with a 500 italic (display), Barlow 400–600 (body and UI), Barlow Semi Condensed 600 (labels). Spectral was chosen for its sturdy, low-contrast strokes and a true italic that holds up on dark backgrounds.

## Audit summary (live site, December 2026)

1. **The service area contradicts itself.** The homepage, footer and structured data say Manhattan, Brooklyn, Queens, Bronx, Staten Island, Long Island, Upstate NY and New Jersey (the JSON-LD adds Connecticut and Pennsylvania). The Estimate Q&A says "we are not serving the LI area at this time" and "currently, we are serving Manhattan, Brooklyn, Queens and Bronx only," while recent projects are in Sagaponack, NY and Monmouth Junction, NJ. → Settle one list and use it everywhere. A visitor in Long Island or New Jersey who finds the Q&A answer will leave.
2. **No social sharing metadata at all.** There are no `og:` or `twitter:` tags on any page checked, so a shared link shows no image and a guessed title. The Reviews page's meta description is a customer's review. → Full Open Graph and Twitter tags with an image and video (this build includes them).
3. **The best content is buried.** The homepage opens with a generic paragraph ("Americans have long embraced natural stones…"), surrounded by a 40-link left sidebar and a right sidebar. The before-and-after photos and Eugene's candid notes, the most convincing thing on the site, start well below the fold. 18 five-star Google reviews sit on a separate page and none appear on the homepage. → Lead with the work, and put reviews on the homepage.
4. **Two H1s on every page.** The header's "Marble Restoration & Stone Care Service" is an H1 sitewide, followed by each page's own H1, and the tagline is an H2 in the header. → One H1 per page; the header becomes plain text.
5. **Conflicting location signals.** The JSON-LD address is 2165 Brigham Street, Brooklyn 11229; the Q&A says "our zip 11235"; and the About page's Google Maps link points to coordinates near Hamilton, NJ (40.18, −74.69). → One address and one map pin everywhere, matching the Google Business Profile.
6. **Dead and mislabeled profile links.** The About page's Google icon links to `abc-stone-inc.business.site` (Google retired Business Profile websites in 2024), and the Houzz link uses a Stack Overflow icon. → Link the real Google profile; fix the icon.
7. **Two identical estimate forms on the homepage**, plus a third CTA image ("Get a free quote") and a "Place order" page. The form's hidden fields have no labels. → One form with labeled fields, a photo upload and a "what happened?" choice.
8. **Experience with no anchor.** "Over 16 years" appears on the homepage, but there's no founding year anywhere to keep it current. → Add a founding year and compute it.
9. **The logo is a 110×115 JPEG**, shown at 80px. It blurs on high-density screens and can't be recolored. → The vector in this build, until the master file turns up.
10. **The owner's photo is a 150px image from 2013.** → A current portrait of Eugene at work would be the single best addition (this build uses an "EA" monogram until then).
11. **Smaller issues:** a "Surounding Areas" typo in the footer, "↑ ↑ TOP ↑ ↑" links, default browser-blue (`#0000FF`) links, and the About page filed under a "Terms" category.

## What's in the redesign

- Utility strip (a labeled `aside`) with call, text and email; sticky header with the logo, anchors and a Free estimate button; working mobile menu (`aria-expanded`, focus moves in, Escape returns focus).
- Hero before/after with the polishing-pad sweep, situation chips, proof band (founder's hands, 16+ years, proposal within 24 hrs, 24/7, 99% on site, 18 reviews).
- Situation tabs (arrow / Home / End keys; vertical on desktop, a swipe row on phones with `aria-orientation` switched) whose panel area reserves the tallest panel's height, so switching never moves the page.
- Eight drag-to-compare projects (range inputs with `aria-valuetext`), a swipe row on phones.
- Eugene's note in his own words, the four-step estimate process from the Q&A, and payment methods.
- Reviews carousel (six real Google reviews, excerpted, first name and initial): pauses on hover and focus, Pause/Play button with `aria-pressed`, prev/next stop autoplay, `aria-live` switches from `off` to `polite` when paused.
- Stones (natural and man-made, from the footer list), service areas linked to the existing area pages, and recent job sites aggregated from the project write-ups.
- Grit ladder set piece, eight-question FAQ (mirrored exactly in `FAQPage` JSON-LD), estimate form, call/text/email cards.
- **Mobile tab bar** (≤980px): logo mark · Fixes · Work · Call (sheet with call, text and email) · **Free estimate** pill ("Estimate" under 430px). It rises with a spring after the hero sweep, stays visible through the footer (footer padded), and marks Fixes or Work with scroll-spy (none elsewhere).

## Spacing, accessibility & performance

- Spacing tokens 8/12/16/24/32/48/64px and fluid section padding `clamp(64px,9vw,112px)`; `--lh-body:1.65`, `--lh-tight:1.06`, `--track-label:.12em`; `text-wrap: balance/pretty`.
- **Color:** the brand blue `#0161C9` is used for fills (white text on it, 5.4:1); blue text uses `#0154AC`; sky `#B1CCD5` is the accent on dark sections.
- **axe-core (WCAG 2.2 AA + best practice): 0 violations at 1440 and 390.** Skip link is the first Tab stop; no visible control under 24px; labeled form fields and swipe regions.
- **Load sequence:** header slides down → headline lines rise from padded masks → lede, CTAs, chips → the slab frame springs in → the pad sweeps left to right and settles → tab bar rises last. Gated on `load` + `document.fonts.ready` + 250ms with a 4s fallback; reduced motion shows the final state; without JS everything is visible.
- One `backdrop-filter` (header), one rAF-throttled scroll handler using `getBoundingClientRect()` (header, scroll-spy, the ladder trigger), no blend modes, only the font weights used. The hero image is preloaded with `fetchpriority="high"`; project images lazy-load.
- Verified at 1440, 390 and 360px: no horizontal overflow, no console errors, tab bar visible at hero, mid-page and footer (with and without reduced motion) and hidden on desktop, exactly one selected tab-bar item in Fixes and Work, no layout shift when switching tabs or ladder steps.

## Notes before launch

- **Logo:** rebuilt from the live 110px JPEG. Replace it with the master vector if ABC Stone has one (one `<symbol id="brand-logo">`, reused everywhere), then regenerate the icons.
- **Photos are ABC Stone's own,** hotlinked from `marblerestoration.us/images/`. Move them to the new host at launch. The side-by-side images carry baked-in "BEFORE/AFTER" labels and a watermark; the compare sliders work with them as they are, but separate before and after files would look cleaner.
- **No invented claims.** Every fact, step and FAQ answer comes from the live homepage, About, Estimate Q&A, Pricing, Payments and Reviews pages and the project write-ups. Reviews are excerpted verbatim with ellipses.
- **Confirm before launch:** the service area (finding 1); the street address and zip (finding 5); the founding year behind "over 16 years"; whether Eugene wants the street address shown (it's in the structured data only); whether "Tec" in one review is the technician; permission to show reviewers' first names and initials.
- **Form:** demo submit handler. Wire it to the existing form endpoint or the inbox, keeping file uploads.

## Files

- `index.html` — the page (inline CSS/JS; Google Fonts and ABC Stone's own photos are the only external requests)
- `logo.svg`, `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest`
- `og/og-video.html` — 1200×630 composition driven by a deterministic `render(t)`; `og/og-video.mp4` (8 s, 60 fps H.264); `og/og-image.jpg` (final frame); `og/og-preview.gif`; `og/og-hero.jpg` (the before/after used in the video)
- `build/` — `template.html` + `build.py` (projects, fixes, reviews, FAQ, JSON-LD → `index.html`), `logo.py`, `og-template.html`, `render.py`, `harness.py`, `tests.py`, `shot.py`

## Social preview & metadata

Beats: the slab frame springs in → the logo and headline land → the polishing pad sweeps the scratched table to a mirror while Grind · Hone · Polish · Buff light up → the pad settles mid-table and the honest note appears → a blue ticker runs the phone, text line and services → the mobile tab bar rises last, then holds. The ticker moves exactly 1px per frame.

`og:url`, the canonical and every absolute URL point at **https://marblerestoration.vercel.app/** for now, so Facebook and LinkedIn scrape this preview rather than the old site. **At launch, find-and-replace `https://marblerestoration.vercel.app` with `https://www.marblerestoration.us`.** Run the URL through the Facebook Sharing Debugger after each change to refresh cached previews.
