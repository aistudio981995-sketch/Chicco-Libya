# Chicco Libya website: project notes

Notes for any Claude session working on this repository.

## The project
- Website concept for the Chicco branches in Libya, prepared by the owner of this repo (an AI consultant) to pitch to the distributor, whom he knows personally. The owner has said he needs a website.
- Branches (from the Chicco Libya Facebook page, confirmed by the user as accurate): Benghazi Venice Street (091-0700042), Tripoli Jaraba Street and Tripoli Hay Al-Andalus (091-4776992). Ben Ashour and Ras Hassan are no longer active. Socials: facebook.com/chiccolibya, Instagram chicco_libya1, TikTok chicco_libya.
- Current version: English. An Arabic-first, right-to-left version comes after the meeting with the distributor.
- The user is not yet happy with the design and will send screenshots and changes.

## Files
- `index.html`: the whole site in one file (HTML, CSS and JS inline). One font from Google Fonts: Readex Pro (drawn for Latin and Arabic together, so the Arabic version will match).
- `logo.svg`: the official Chicco logo, supplied by the user.
- `README.md`: overview and the to-do list for after the meeting.

## Design
- Look: a calm, premium baby retailer (reference: Bugaboo, Cybex, Stokke, Nuna, chicco.it), not a playful template. Designed mobile first at 390px; most visitors are on phones.
- Colours: navy `#263B83` (dark `#1A2A5E`), red `#E33340` (buttons `#C92835`), WhatsApp green `#1A7F4B`. Backgrounds are white, neutral `#F5F6F9` (also behind every product cut-out and photo tile), one sky tint `#EAF6FB` (shop by age only), one navy band (WhatsApp offers) and the navy-dark footer. No pastel section or card backgrounds, no background gradients.
- Shape: inputs 8px radius, tags 4px, cards and image tiles 12px, the quick-view sheet 20px, buttons and the floating button fully round (the only pills). Cards are flat: a 1px `#E6E8EF` border or nothing, no shadows. Shadows only on the scrolled header (1px line), the floating button and the menu drawer. Input, outline-button and inactive-dot borders use `--line-strong` `#8A91AB` (3:1 contrast).
- Type: Readex Pro only. Body 400 16/1.6; headings 600 with tight tracking (`.display` for the h1 30 to 52px, hero slide titles 34px phone / 48 to 64px desktop, h2 26 to 40px, story titles 26 to 40px, h3 17 to 19px). `text-wrap:balance` on headings, `pretty` on paragraphs. Small labels are 12px uppercase navy text, used sparingly (no uppercase or letter-spacing in Arabic). Sentence case everywhere. Section headers are start aligned. The only h1 is the intro line "The official home of Chicco in Libya"; hero slides use h2.
- Spacing: 4/8/12/16/24/32/48/64/96 scale. Gutter 16px phone, 24px tablet, 32px desktop; max width 1200px; section padding 56px phone, 96px desktop.
- Icons: one line set in an inline SVG sprite at the top of `<body>` (`<use href="#i-…">`, 24px grid, 1.5 stroke, `currentColor`, no tiles behind them). Brand marks (WhatsApp, Facebook, Instagram, TikTok) are the only filled glyphs; the real WhatsApp glyph is used wherever an action opens WhatsApp. In JS, `icon('name')` returns a sprite icon.
- On phones, products, parent guides and the age cards are horizontal swipe rails (`.rail`) with a peek of the next card and a thin position bar underneath (`.rail-bar`, driven by JS); on desktop they become grids.
- Shopping flow stays on the page: categories filter the product grid, age picks and product cards open a quick view (`<dialog class="sheet">`, a bottom sheet on phones, centred on desktop) where the visitor picks a branch and reserves on WhatsApp. Product cards have a quiet "Reserve" link, not a button wall. Wording is "Reserve", never "Order" or "Shop now" (there is no checkout). The offers list is a WhatsApp join link, not a phone-number form (no data stored on the site).
- RTL ready: use logical properties only (`margin-inline-*`, `inset-inline-*`, `text-align:start`, `border-start-end-radius`). Directional icons carry `.i-dir` and mirror under `[dir=rtl]`; scroll maths use `Math.abs(scrollLeft)`. Phone numbers sit in `.num` (isolated, left to right).
- Motion is purposeful and small: on phones the hero is a native swipe row (follows the finger, no autoplay); on desktop it crossfades with a slow 1.04 to 1 settle on the photo, a progress fill on the current dot that advances the slide, a pause button, and arrows on mouse devices. Press states (scale .97), image zoom on desktop hover, a sliding tab underline, view-transition crossfades when tabs, filters or ages change, `@starting-style` entrances for the menu, search row and quick view. No decorative or infinite animation, no scroll reveals, no parallax. `prefers-reduced-motion` turns transitions off and stops autoplay.
- Sections in order: concept bar, announcement bar, sticky header (logo, search icon that opens a search row, branch icon, عربي link, menu), hero (Seety 2 Trio, Next2Me Magic Evo; photo on top and text below on phones; "See details" opens the quick view), intro (the h1) with a four-point trust row, shop by age (interactive), shop by category (photo tiles that filter the products), advice: two editorial chapters with large photos (car seat fitting `#help-carseat`, strollers `#help-stroller`, alternating sides on desktop, full bleed on phones), featured products (tabs, filter note, cards), AI WhatsApp assistant preview (a plain chat panel, no phone mockup), parent guides (expandable), warranty, parts and repairs (list rows), visit a branch, WhatsApp offers band, footer. The floating button is a WhatsApp-green circle (a "Chat with us" pill on desktop).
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
- Accessibility baseline (WCAG 2.2 AA): visible focus ring via `--focus` (white on dark sections), 24px minimum targets (44px for main controls), carousel pause control, Escape closes the menu, search and quick view, tabs support arrow keys.
- GitHub Pages: the repo is public, served from `main`, root. Live link: https://aistudio981995-sketch.github.io/Chicco-Libya/
