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
- Brand colours from the logo: navy `#263B83` (dark `#1A2A5E`), red `#E33340` (buttons `#C92835` for contrast), plus pastels: sky `#7FCDE6`, butter, peach, mint, lilac, pink. WhatsApp green `#1A7F4B`.
- Inspirations the user chose: the Kidioz kids-store template (cloud-edged sections, doodles, shop-by-age cards, category pills, product tabs, blog-style guide cards, coloured newsletter band) and chiccousa.com (announcement bar, two-row header with search and buying-guide menu, large product-led hero with white SHOP NOW pill, floating Contact Us button).
- Sections in order: concept bar, announcement bar, header, hero carousel (Seety 2 Trio, Next2Me Magic Evo, car seat fitting), intro, shop by age (interactive), categories, buying help (car seat, stroller), why shop with us, featured products with tabs, product line strip, service features, AI WhatsApp assistant preview, parent guides (expandable), product support, branches, WhatsApp offers sign-up, footer.
- Photos: official Chicco images, hotlinked from Chicco's library (`PHOTO` = cut-out product shots on cdn.artsana.com, `SCENE` = lifestyle shots on chicco.it). The user approved this; the branch owner has brand permission. If a photo fails to load, the flat SVG from the `ART` object is shown instead. To find more, search chicco.it and take the cdn.artsana.com image URL.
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
