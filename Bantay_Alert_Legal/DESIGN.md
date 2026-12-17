# Design

> Maintained with frontend-god-mode.
> Source of truth for typography, color, motion, layout, and component tokens.
> Read this before changing the UI.

## Aesthetic direction

An institutional information website inspired by Southern Leyte State University's spacious masthead, horizontal navigation, wide navy banner, and structured content columns, adapted to Bantay Alert's legal and support content.

## Dials

- DESIGN_VARIANCE: 4 / 10 — consistent, restrained institutional layouts.
- MOTION_INTENSITY: 2 / 10 — small navigation and arrow transitions only.
- VISUAL_DENSITY: 4 / 10 — clear grouping and comfortable reading space.

## Type stack

- Display and body: `Aptos, Inter, 'Segoe UI', sans-serif`.
- Inter variable weights 400–700 are loaded locally from `assets/fonts/inter-latin.woff2`, with `font-display: swap` and an HTML preload.
- Aptos is used only if present on the visitor's device; it is not redistributed.
- This stack intentionally matches the user's reference, overriding the design skill's generic Inter restriction.
- Headings use weight 600 and slightly negative tracking. Navigation uses 500. Eyebrows use 600 with restrained uppercase tracking.
- Body line-height: 1.7; document line-height: 1.85; document reading width: 65ch.

## Color tokens

The exact implementation tokens are in `assets/site.css`.

| Token | Light mode | Purpose |
| --- | --- | --- |
| `--canvas` | `#fdfefe` | Main background |
| `--surface` | `#f3f6fa` | Secondary sections |
| `--text` | `#25354b` | Body text |
| `--muted` | `#5c6879` | Secondary text |
| `--heading` | `#142f58` | Headings and section rules |
| `--navy` | `#142f58` | Banners and active navigation |
| `--navy-deep` | `#102746` | Utility bar and footer |
| `--gold` | `#d7ba7d` | Small decorative accents on navy |
| `--link` | `#234f85` | Links on light surfaces |
| `--border` | `#dce3ec` | Quiet separators |
| `--notice` | `#f8f5ee` | Emergency and explanation notices |

Automatic dark mode changes content surfaces and foregrounds while retaining the navy brand sections. Gold is decorative or used on navy; do not use it as small text on light backgrounds.

## Shadows

No decorative shadows. Group content with whitespace, backgrounds, and one-pixel rules. Components have square corners to match the institutional direction.

## Motion

- CSS only: 180ms `cubic-bezier(.16, 1, .3, 1)`.
- Animate only arrow translations and navigation underline transforms.
- Respect `prefers-reduced-motion` for transitions and smooth scrolling.
- No autoplay, carousels, looping decorations, or motion library.

## Layout

- Container: 1160px maximum, 32px side gutters; 20px gutters on mobile.
- Masthead: utility strip, centered brand, balanced supporting labels, and separate navigation row.
- Home banner: left-aligned title and links; original decorative brand emblem on the right.
- Main homepage area: policy rows on the left, contact panel on the right.
- Legal pages: navy title banner, 250px sticky section index, and 65ch document column.
- At 900px the section index becomes an in-flow disclosure; at 760px navigation becomes a button-controlled menu.
- Without JavaScript, navigation and section indexes remain expanded and usable.
- Footer: brand summary, policy navigation, and contact details.
- Print: hide site chrome and indexes, retain document titles, metadata, and all policy text.

## Component inventory

Static HTML: institutional header, responsive navigation, hero banner, emergency notice, policy link rows, contact panel, about section, document banner, section index, legal reading column, and common footer.

Shared files: `assets/site.css`, `assets/site.js`, `assets/brand-mark.svg`, `assets/community-emblem.svg`, and the locally hosted font and license.

## Project-specific rules

- Preserve policy wording, revision dates, version numbers, and existing section IDs during visual edits.
- Keep existing `.html` routes, including the underscore in `data_deletion.html`.
- Preserve the full deletion-request mailto draft and its explanatory text.
- Never imply this website or support mailbox is an emergency reporting channel.
- Do not add official university or government seals, invented support numbers, response times, statistics, or affiliations.
- No external runtime dependencies, tracking, or remote fonts.
- Keep headers and footers consistent across all four static pages.

## Brand voice

Clear, calm, and practical. Use specific labels such as “Privacy Policy” and “Email a deletion request.” Avoid promotional claims and legal promises that are not in the existing content.

## Accessibility floor

- Body text contrast at least 4.5:1, and visible keyboard focus.
- Semantic landmarks, one h1 per page, and descriptive navigation labels.
- Mobile navigation controls, menu links, and section-index links at least 44px high.
- Decorative SVGs are hidden from assistive technology.
- Keep skip links, native anchors, reduced motion, dark mode, and print support.
- Escape closes an open mobile menu and returns focus to its button.

## Last updated

- 2026-12-17 — Redesigned all four pages around the SLSU reference; retained all 29 legal sections and their metadata.
