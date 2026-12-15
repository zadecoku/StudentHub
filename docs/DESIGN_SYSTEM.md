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
| Active navigation link | `#4338CA` on `#EEF2FF` | 7.07 |
| Development notice status | `#3730A3` on `#EEF2FF` | 8.88 |
| Preview secondary text | `#4B5563` on `#FFFFFF` | 7.56 |
| Preview chip, lavender tile | `#3730A3` on `#E0E7FF` | 8.06 |
| Calendar day / marked day | `#374151` on `#F3F4F6` / `#FFFFFF` on `#4F46E5` | 9.37 / 6.29 |
| Preview caption, footer text, planned step | `#D1D5DB` on `#111827` | 12.04 |
| Completed step | `#6EE7B7` on `#111827` | 11.64 |
| Completed marker icon | `#111827` on `#10B981` | 6.99 |
| Pillar numbers (indigo, lavender, emerald) | `#4338CA`, `#3730A3`, `#047857` on `#FFFFFF` | 7.90, 9.93, 5.48 |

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
| `lead` | Introductory paragraphs, at most 40rem wide |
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
| Navigation | `partials/site_header.html`; add `data-section-link` to in-page links | Menu toggle on small screens; links stay visible without JavaScript; Escape, a link or a click outside closes it. The link of the section in view gets `aria-current="location"`, shown by colour plus an underline (desktop) or side bar (mobile) |
| Card | `card`; add `card-interactive` only when the card is clickable | Use `icon-tile` for a leading icon |
| Badge | `badge` plus `badge-brand`, `badge-success`, `badge-neutral` or `badge-warning` | Always includes text; colour is never the only signal |
| Alert | `components/alert.html` with `tone`, `title` and `message` | Set `live` only when the alert appears after a user action |
| Form field | `components/field.html` with a bound field; widget class `input` | Connects label, help text and errors; marks required fields visually and in words |
| Loading | `components/loading.html`; `skeleton` for placeholders | Announced through `role="status"`; animation slows when reduced motion is preferred |
| Empty state | `components/empty_state.html` | Explains why it is empty and, if possible, what to do next |
| Error state | `components/error_state.html` | Optional retry link; announced as an alert |
| Footer | `partials/site_footer.html` | Brand, tagline, mission, in-page navigation and development status. Never add contacts, social accounts or registration details until they exist |
| Conceptual preview | `preview`, `preview-frame`, `preview-card` (landing hero) | A `figure` whose cards are `aria-hidden`; the visible `figcaption` must say it is an illustration and that the features are not available. Shows no people, counts, partners or real dates. Below 640 px it shows two cards, approved by the owner on 2026-12-15 on condition that no meaningful content or accessibility information is lost; the caption is always shown |
| Pillars | `pillars` and `pillar` with `pillar-indigo`, `pillar-lavender` or `pillar-emerald` | One connected panel for a short set of ideas, not separate cards; not clickable, so no hover effect |
| Development notice | `notice` | Welcoming status message that still states plainly what cannot be used yet |
| Compact list | `later-list` and `later-item` | Secondary items, so they do not repeat the card grid |
| Principles list | `principles` and `principle` | Icon, heading and text rows separated by rules |
| Timeline | `timeline`, `timeline-step` with `timeline-done`, `timeline-current`, `timeline-next` or `timeline-planned` | Ordered list; each state is written as text; a step in progress has `aria-current="step"`; `next` marks the following step when it has not started. States must match PROJECT_STATUS.md; no percentages |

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

Titles and headings use sentence case, as is normal in Albanian ("Biblioteka akademike", not "Biblioteka Akademike"). Use these terms consistently:

| Concept | Term |
|---|---|
| Competitions | konkurse |
| Human moderation | moderim njerëzor |
| In progress / planned / completed | Në vazhdim / Në plan / Përfunduar |
| Tracking | gjurmim |
| Pilot | faza pilot |

The motto *Nga studentët, për studentët.* and the tagline *Connect. Learn. Grow.* are brand text and are not translated; the tagline is marked `lang="en"`.

## Not yet included

- **Dark mode (DD-05):** the semantic tokens are ready; the dark values are not designed.
- **HTMX (DD-13):** added when the first interactive feature needs it.
- **Components without a current use:** for example, modals, tabs and pagination. These are added with the feature that needs them.
