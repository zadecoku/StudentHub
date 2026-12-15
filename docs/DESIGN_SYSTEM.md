# Design System

This document defines how StudentHub looks and how interface components are used. The brand decision and its contrast basis are ADR-014 in [DECISIONS.md](DECISIONS.md). To see every component live, open `/design/` in local development; that page is disabled outside development.

## Identity

| Element | Value |
|---|---|
| Name | StudentHub |
| Tagline | *Connect. Learn. Grow.* Kept in English as a brand line, marked `lang="en"` |
| Motto | *Nga studentët, për studentët.* |
| Character | Modern, welcoming, academic; never a generic admin panel |
| Logo | Three connected nodes in an Indigo tile: connect, learn, grow (`templates/icons/logo.svg`) |

## Sources

| Item | Location |
|---|---|
| Stylesheet source and tokens | `assets/css/app.css` |
| Built stylesheet (generated, not committed) | `static/css/app.css` |
| Layout and shared partials | `templates/base.html`, `templates/partials/` |
| Components | `templates/components/` |
| Icons | `templates/icons/` (inline SVG, drawn for StudentHub) |
| Fonts | `static/fonts/` (self-hosted, with licences) |

## Colour tokens

Tailwind's default palette is removed, so only these tokens exist. Templates use tokens or semantic names and never raw colour values. The logo, favicon and `theme-color` meta tag are fixed brand artwork and are the only exceptions.

| Token | Value | Notes |
|---|---|---|
| `brand-600` | `#4F46E5` | Indigo, the primary brand colour |
| `brand-700` | `#4338CA` | Hover state; eyebrow text |
| `brand-400` | `#818CF8` | Lavender; for dark backgrounds only |
| `brand-50` to `brand-950` | Indigo scale | Tints for badges, alerts and tiles |
| `navy-900` | `#111827` | Dark Navy; main text and dark sections |
| `navy-50` | `#F8FAFC` | Off White; page background |
| `navy-600` | `#4B5563` | Muted text |
| `emerald-500` | `#10B981` | Accent only; never text on light backgrounds |
| `emerald-700` | `#047857` | Success text |
| `danger-700`, `warning-700` | `#B91C1C`, `#B45309` | Error and warning text |

**Semantic tokens** (`canvas`, `surface`, `ink`, `ink-muted`, `line`, `primary`, `primary-hover`, `on-primary`) are CSS variables in `:root`. Components use them, so a future dark mode (DD-05) overrides one block instead of every template.

### Measured contrast

Ratios are calculated with the WCAG formula. Translucent backgrounds are measured after blending onto Dark Navy. Text needs at least 4.5:1; focus rings and borders need at least 3:1.

| Use | Pair | Ratio |
|---|---|---:|
| Body text | `#111827` on `#F8FAFC` | 16.96 |
| Muted text | `#4B5563` on `#F8FAFC` | 7.22 |
| Primary button | `#FFFFFF` on `#4F46E5` | 6.29 |
| Eyebrow, dark section | `#A5B4FC` on `#111827` | 8.90 |
| Success badge and alert | `#047857` on `#ECFDF5` | 5.21 |
| Warning badge and alert | `#B45309` on `#FFFBEB` | 4.84 |
| Error alert | `#B91C1C` on `#FEF2F2` | 5.91 |
| Status badge, dark section | `#6EE7B7` on blended `#112B32` | 9.73 |
| Input placeholder | `#6B7280` on `#FFFFFF` | 4.83 |
| Focus ring, light (non-text) | `#4F46E5` on `#FFFFFF` | 6.29 |
| Focus ring, dark (non-text) | `#818CF8` on `#111827` | 5.95 |
| Input border (non-text) | `#6B7280` on `#FFFFFF` | 4.83 |

**Rule:** on dark surfaces, add the `on-dark` class. It switches the focus ring to Lavender, because Indigo on Dark Navy is only 2.82:1.

## Typography

| Role | Font | Notes |
|---|---|---|
| Headings | Plus Jakarta Sans (variable, 200–800) | Tight tracking, balanced wrapping |
| Body and interface | Inter (variable, 100–900) | 16 px base, 1.6 line height |

- Both fonts are self-hosted under the SIL Open Font License 1.1, with the licence beside the files. Basic and extended Latin subsets cover ë and ç.
- The basic Latin files are preloaded, and the fonts use `font-display: swap`.

| Class | Use |
|---|---|
| `heading-xl` | Page hero, one per page |
| `heading-lg` | Section titles |
| `heading-md` | Card and component titles |
| `lead` | Introductory paragraphs, limited to about 40 characters wide |
| `eyebrow` | Short uppercase label above a heading |

## Layout

- **Mobile first:** base styles target small screens. Breakpoints are `sm` 40rem, `md` 48rem, `lg` 64rem and `xl` 80rem.
- **Containers:** `container-page` is centred with a 76rem maximum width and padding of 1.25rem, rising to 2rem from `md`.
- **Sections:** `section` adds vertical rhythm; alternate the `canvas`, `surface` and dark backgrounds to separate sections.
- **Headings:** one `h1` per page, with no skipped levels.
- **Sticky header:** `html` has `scroll-padding-top`, so anchor targets and focused elements are not hidden under it.

## Components

| Component | How to use | Notes |
|---|---|---|
| Button | `btn` plus `btn-primary`, `btn-secondary` or `btn-ghost`; `btn-lg` for larger | At least 44 px high; icons are sized automatically; one primary action per area |
| Navigation | `partials/site_header.html` | Menu toggle on small screens; links stay visible without JavaScript; Escape closes and returns focus |
| Card | `card`; add `card-interactive` only when the card is clickable | Use `icon-tile` for a leading icon |
| Badge | `badge` plus `badge-brand`, `badge-success`, `badge-neutral` or `badge-warning` | Always includes text; colour is never the only signal |
| Alert | `components/alert.html` with `tone`, `title` and `message` | Set `live` only when the alert appears after a user action |
| Form field | `components/field.html` with a bound field; widget class `input` | Connects label, help text and errors; marks required fields visually and in words |
| Loading | `components/loading.html`; `skeleton` for placeholders | Announced through `role="status"`; animation slows when reduced motion is preferred |
| Empty state | `components/empty_state.html` | Explains why it is empty and, if possible, what to do next |
| Error state | `components/error_state.html` | Optional retry link; announced as an alert |
| Footer | `partials/site_footer.html` | Brand, mission, navigation and development status |

## Accessibility rules

These rules apply to every page. Automated checks cannot confirm all of them, so they are also part of each phase's manual review.

- Every page has a skip link as its first focusable element.
- Every interactive element is reachable and usable with a keyboard, with a visible focus ring.
- Touch targets are at least 44 by 44 pixels.
- Icons are decorative (`aria-hidden="true"`) unless they are the only content of a control, which then needs a label.
- Text in another language is marked with `lang`.
- No information is conveyed by colour alone.
- Motion respects `prefers-reduced-motion`.
- Content remains usable at 320 px wide and at 200% zoom.

## Content tone

Albanian copy is direct and friendly, using the informal *ti* with students. Planned features are always labelled as planned. Never invent numbers, partners, testimonials or availability.

## Not yet included

- **Dark mode (DD-05):** the semantic tokens are ready; the dark values are not designed.
- **HTMX (DD-13):** added when the first interactive feature needs it.
- **Components without a current use:** for example, modals, tabs and pagination. These are added with the feature that needs them.
