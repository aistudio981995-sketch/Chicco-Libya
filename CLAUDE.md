# Chicco Libya website: project notes

Notes for any Claude session working on this repository.

## The project
- Website concept for the Chicco branches in Libya, prepared by the owner of this repo (an AI consultant) to pitch to the distributor, whom he knows personally. The owner has said he needs a website.
- Branches (from the Chicco Libya Facebook page, confirmed by the user as accurate): Benghazi Venice Street (091-0700042), Tripoli Jaraba Street and Tripoli Hay Al-Andalus (091-4776992). Ben Ashour and Ras Hassan are no longer active. Socials: facebook.com/chiccolibya, Instagram chicco_libya1, TikTok chicco_libya.
- Current version: English. An Arabic-first, right-to-left version comes after the meeting with the distributor.
- The user is not yet happy with the design and will send screenshots and changes.

## Files
- `index.html`: the whole site in one file (HTML, CSS and JS inline). Fonts from Google Fonts (Open Sans body, Nunito headings).
- `logo.svg`: the official Chicco logo, supplied by the user.
- `README.md`: overview and the to-do list for after the meeting.

## Design
- Look: a calm, premium baby retailer (reference: Bugaboo, Cybex, Stokke, Nuna, chicco.it), not a playful template. Designed mobile first at 390px; most visitors are on phones.
- Colours: navy `#263B83` (dark `#1A2A5E`), red `#E33340` (buttons `#C92835`), WhatsApp green `#1A7F4B`. Backgrounds are white, neutral `#F5F6F9` (also behind every product cut-out and photo tile), one sky tint `#EAF6FB` (shop by age only), one navy band (WhatsApp offers) and the navy-dark footer. No pastel section or card backgrounds, no background gradients.
- Shape: inputs 8px radius, tags 4px, cards and image tiles 12px, buttons and the floating button fully round (the only pills). Cards are flat: a 1px `#E6E8EF` border or nothing, no shadows. Shadows only on the scrolled header (1px line), the floating button and the menu drawer.
- Type: Open Sans body 16/1.55, Nunito 800 headings (hero 32px phone / 52px desktop, h2 24 to 34px, h3 17 to 20px). Small labels are 12px uppercase navy text, used sparingly. Sentence case everywhere. Section headers are left aligned.
- Spacing: 4/8/12/16/24/32/48/64/96 scale. Gutter 16px phone, 24px tablet, 32px desktop; max width 1200px; section padding 48px phone, 80px desktop.
- Icons: one line set in an inline SVG sprite at the top of `<body>` (`<use href="#i-…">`, 24px grid, 1.5 stroke, `currentColor`, no tiles behind them). Brand marks (WhatsApp, Facebook, Instagram, TikTok) are the only filled glyphs; the real WhatsApp glyph is used wherever an action opens WhatsApp. In JS, `icon('name')` returns a sprite icon.
- On phones, products, parent guides and the age cards are horizontal swipe rails (`.rail`) with a peek of the next card; on desktop they become grids.
- Motion is minimal: hero crossfade with swipe and dots (arrows only on desktop mouse devices), 150ms press states, 1.03 image zoom on desktop hover, tab underline, header line on scroll, a fade when the age changes. No decorative or infinite animation, no scroll reveals. `prefers-reduced-motion` turns transitions off and stops autoplay.
- Sections in order: concept bar, announcement bar ("Reserve on WhatsApp · collect in store"), sticky header (logo, search icon that opens a search row, branch icon, عربي link, menu), hero carousel (Seety 2 Trio, Next2Me Magic Evo, car seat fitting; photo on top and text below on phones), intro with a four-point trust row, shop by age (interactive), shop by category (3-column photo tiles), need help choosing (car seat and stroller cards, linking to the guides), featured products (tabs and cards), AI WhatsApp assistant preview, parent guides (expandable), warranty, parts and repairs (list rows), branches, WhatsApp offers sign-up, footer. The floating button is a WhatsApp-green circle (a "Chat with us" pill on desktop).
- Photos: official Chicco images, hotlinked from Chicco's library (`PHOTO` = cut-out product shots on cdn.artsana.com, `SCENE` = lifestyle shots on chicco.it). The user approved this; the branch owner has brand permission. If a photo fails to load, the flat SVG from the `ART` object is shown instead (`photoFail`, and `heroFail` for the hero; `PH_ART` maps each product photo to its illustration). To find more, search chicco.it and take the cdn.artsana.com image URL.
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
- GitHub Pages: the repo is public, served from `main`, root. Live link: https://aistudio981995-sketch.github.io/Chicco-Libya/
