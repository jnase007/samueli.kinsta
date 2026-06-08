# Samueli Foundation — 2026 OC Jewish Demography Study Website

## Project Overview
WordPress + Elementor Pro site on Kinsta staging. Single-page scrolling homepage + 2 supporting pages.

## Access
- URL: https://samueli.kinsta.cloud/wp-admin
- Username: brandastic
- Password: 3Ml:&o]O(.j^5IjO
- Stack: Elementor Pro + Hello Elementor theme

## Pages
1. **Homepage** — Long scrolling with scroll animations, charts, maps, flip cards
2. **Reports** — Community Findings + Research Report download sections
3. **FAQs** — Accordion Q&A with placeholder content

## Navigation (sticky header + footer)
- Logo/Title: "2026 Orange County Jewish Demography Study"
- Menu: Home | Reports | FAQs
- Right side: Orange "Download Full Report" button

## Color Palette
- Dark Navy: #1B2A4A
- Bright Orange (accent/CTAs): #F37021
- Royal Blue (titles): #2E5DAA
- Overview Card Blue: #0077B6 / #2E5DAA
- Daily Life Sage/Olive: #4A7A6A / #8A9A5B
- Jewish Life Teal: #1A7A7A / #00B2A9
- Hot Topics Coral: #E8735A
- Background: #F8F9FA
- Body text: #444444

## Homepage Sections (scroll order)
1. Hero/Title with animated entrance
2. "93,500 Stories. One Community." — animated reveal
3. Four Section Cards — slide in one-by-one
4. Overview button highlight → body copy scroll-in
5. Mini-report buttons highlight sequentially
6. Section 01: Overview — Key stats (93,500 / 57,000 / 5%), Age chart, Gender, Geography maps, Region by Age, Employment pie, Education bars
7. Section 02: Daily Life — Flip cards + book mockup + download
8. Section 03: Jewish Life — Flip cards + book mockup + download
9. Section 04: Hot Topics — Flip cards + book mockup + download
10. Learn More → Reports page link

## Charts (Chart.js via HTML widget)
- Age Distribution: grouped bar (3 series: OC Jewish, OC Pop, US Jewish)
- Region by Age: grouped bar
- Employment Status: donut/ring (62% Working, 30% Retired, 8% Other)
- Educational Attainment: bar chart

## Map
- OC ZIP code choropleth (3 views: all, member/non-member, with children)
- Legend: 0-50 to 3,001+ graduated color scale
- SVG or Leaflet.js

## Animations
- GSAP or Elementor motion effects
- Hero: logo elements come together, type fades in
- Four cards: slide in one-by-one on scroll
- Overview button: highlight + body copy scroll-in
- Charts: animate on scroll
- Cards: flip on hover
- Vertical dotted lines + orange arrows connect sections

## Design System
- Serif font for headlines (Playfair Display or similar)
- Sans-serif for body (Open Sans, Lato, or Montserrat)
- Star of David subtle pattern on colored sections (CSS/SVG)
- Rounded corners on cards (~12-16px)
- Thin top bar (~4-6px, navy)

## Key Requirements
- Everything editable in Elementor (FAQs = Accordion widget, text = Text Editor, cards = containers)
- Charts in Custom HTML widget with commented code
- Fully responsive / mobile-first
- SEO-friendly headings + alt text
- Fast loading — optimized images

## Still Needed
- [ ] Logos: Brandeis, Samueli Foundation, NORC
- [ ] Book mockup images (mini reports)
- [ ] OC map SVG/image
- [ ] Star pattern asset
- [ ] Actual PDF files to link (full report, mini reports, data tables)
