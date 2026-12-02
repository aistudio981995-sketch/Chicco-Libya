# Chicco Libya website: project notes

Notes for any Claude session working on this repository.

## The project
- Website concept for the Chicco branches in Libya, prepared by the owner of this repo (an AI consultant) to pitch to the distributor, whom he knows personally. The owner has said he needs a website.
- Branches (from the Chicco Libya Facebook page, confirmed by the user as accurate): Benghazi Venice Street (091-0700042), Tripoli Jaraba Street and Tripoli Hay Al-Andalus (091-4776992). Ben Ashour and Ras Hassan are no longer active. Socials: facebook.com/chiccolibya, Instagram chicco_libya1, TikTok chicco_libya.
- Current version: English. An Arabic-first, right-to-left version comes after the meeting with the distributor.
- The user is not yet happy with the design and will send screenshots and changes.

## Files
- `index.html`: the whole site in one file (HTML, CSS and JS inline). One font from Google Fonts: Montserrat (as chicco.it); add an Arabic face for the Arabic version.
- `logo.svg`: the official Chicco logo, supplied by the user.
- `README.md`: overview and the to-do list for after the meeting.

## Design
- Look: the official Chicco web standard, measured on chicco.it and chicco.ae (the official Middle East site, EN/AR). The user said (2026-12-02) the earlier colourful version looked like a "fake" Chicco reseller; this site is the official agent, so it must read like Chicco's own sites. Quiet, white and light grey, photography carries the colour. No colour blocks, tickers, pills, red accent words, blobs, doodles, pastel sections or emoji. Designed mobile first at 390px; most visitors are on phones.
- Colours: ink `#1D1F2D` (headings, buttons, `--navy`/`--navy-dark` now alias it), body text `#333`, muted `#6B6E78`, panels `#F5F5F5`, lines `#E3E4E8`, strong lines `#808288`. Red `#E83552` only for small labels (eyebrows) and promos, never for buttons or whole sections. The logo keeps its own navy `#263B83` and red; never recolour it or put it in a box. WhatsApp green only on the floating button and the chat panel header; WhatsApp buttons are ink with a `#25D366` glyph. `<em>` in headings inherits the heading colour (no accent words).
- Shape: square everything (radius 0: buttons, cards, inputs, tiles, sheet, panels), as on chicco.it. The only round element is the WhatsApp floating button. Cards: white with a 1px `#E3E4E8` border, cut-out product photo on white. Soft shadows only on the floating button, menu drawer and quick-view sheet.
- Type: Montserrat 400/500/600/700 (the chicco.it face). Body 16/1.6 in `#333`. Section titles (h2) are uppercase, bold, centred, about 22 to 30px; the intro h1 uses the same style. Hero titles uppercase bold. Buttons uppercase 13px 700, 50px tall, ink background. Text links uppercase and underlined. Eyebrow labels 12px uppercase red. `text-wrap:balance` on headings. Arabic later: no uppercase or letter-spacing; pair Montserrat with an Arabic face such as Almarai or Tajawal (Montserrat has no Arabic). The only h1 is "The official home of Chicco in Libya"; hero slides use h2.
- Spacing: 4/8/12/16/24/32/48/64/96 scale. Gutter 16px phone, 24px tablet, 32px desktop; max width 1200px; section padding 56px phone, 96px desktop.
- Icons: one line set in an inline SVG sprite at the top of `<body>` (`<use href="#i-…">`, 24px grid, 1.5 stroke, `currentColor`, no tiles behind them). Brand marks (WhatsApp, Facebook, Instagram, TikTok) are the only filled glyphs; the real WhatsApp glyph is used wherever an action opens WhatsApp. In JS, `icon('name')` returns a sprite icon.
- On phones, products, parent guides and the age cards are horizontal swipe rails (`.rail`) with a peek of the next card and a thin position bar underneath (`.rail-bar`, driven by JS); on desktop they become grids.
- Shopping flow stays on the page: categories filter the product grid, age picks and product cards open a quick view (`<dialog class="sheet">`, a bottom sheet on phones, centred on desktop) where the visitor picks a branch and reserves on WhatsApp. Product cards have one dark "Reserve" button, as chicco.it cards do. Wording is "Reserve", never "Order" or "Shop now" (there is no checkout). The offers list is a WhatsApp join link, not a phone-number form (no data stored on the site).
- RTL ready: use logical properties only (`margin-inline-*`, `inset-inline-*`, `text-align:start`, `border-start-end-radius`). Directional icons carry `.i-dir` and mirror under `[dir=rtl]`; scroll maths use `Math.abs(scrollLeft)`. Phone numbers sit in `.num` (isolated, left to right).
- Motion: quiet only. Sections and cards fade up 16px once as they enter (`.rv` + IntersectionObserver, only when JS adds `.motion` to `<html>`), the hero photo settles on load, product images zoom slightly on hover. All off under `prefers-reduced-motion`. Phones: the hero is a native swipe row, no autoplay. Desktop: hero crossfade with dash indicators (as chicco.it), pause button and arrows. Sliding tab underline, view-transition crossfades and `@starting-style` sheet entrance stay. No ticker, scroll progress bar, split-word reveals, parallax, cursor effects, bouncing or spinning.
- Sections in order: concept bar, announcement bar, sticky header (logo, nav, a visible search field on desktop / search icon on phones, branch icon, عربي link, menu), hero (Seety 2 Trio, Next2Me Magic Evo; phones: photo on top, grey text panel below; desktop: grey text panel beside the photo, no scrim; CTA "Discover" opens the quick view), intro ("Italian baby care since 1958" label, the h1, a grey four-point trust strip), shop by age (interactive), shop by category (cut-out tiles that filter the products), advice: two chapters with large photos and grey text panels (car seat fitting `#help-carseat`, strollers `#help-stroller`), featured products (tabs, filter note, cards with a full-width dark "Reserve" button), AI WhatsApp assistant preview (grey section, plain chat panel), parent guides, warranty, parts and repairs, visit a branch, WhatsApp offers band (white, centred), light grey footer with Shop, Help, Chicco World (chicco.com, product safety alerts, declarations of conformity, Artsana Group) and Visit columns. The floating button is a WhatsApp-green circle (a "Chat with us" pill on desktop).
- Photos: official Chicco images, hotlinked from Chicco's library (`PHOTO` = cut-out product shots on cdn.artsana.com, `SCENE` = lifestyle shots on chicco.it). The user approved this; the branch owner has brand permission. If a photo fails to load, a quiet neutral tile with a faded logo is shown (`photoFail`, `heroFail`), never illustrations. To find more, search chicco.it and take the cdn.artsana.com image URL. Prefer 1280px images for anything shown large.
- Placeholders that need the distributor (such as opening hours) are shown as small yellow tags.
- `logo.svg` is the official logo; keep it.

## Libya-specific rules
- WhatsApp is the main channel: every product, category, branch and support action opens WhatsApp with a pre-filled message. Set the number in `WHATSAPP_NUMBER` in the script; until then buttons show a preview message.
- Reserve online, pay and collect in store. Delivery and payment methods are unconfirmed.
- "Genuine from the official distributor" is a key selling point over parallel imports.

## Working rules
- Keep the "Concept preview" label and `noindex` until the distributor approves and confirms brand permission for a Chicco Libya website.
- No invented facts: prices, opening hours, phone numbers, warranty terms and delivery stay as placeholders until confirmed.
- No fake customer reviews or testimonials. Don't copy photos or page designs from chiccousa.com.
- Keep the site working well on phones (most Libyan customers browse on mobile).
- Accessibility baseline (WCAG 2.2 AA): visible focus ring via `--focus`, 24px minimum targets (44px for main controls), carousel pause control, Escape closes the menu, search and quick view, tabs support arrow keys.
- GitHub Pages: the repo is public, served from `main`, root. Live link: https://aistudio981995-sketch.github.io/Chicco-Libya/
