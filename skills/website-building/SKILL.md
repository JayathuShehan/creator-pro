---
name: website-building
description: Design and build websites, landing pages, link-in-bio pages, lead-magnet opt-in pages and web dashboards with distinctive visuals — color systems, layout, modern UI (glass cards, bento grids), and interactive scroll/cursor effects (particle scatter, exploded view, jelly scroll, photo tunnel, blueprint reveal). Use when the user asks to build or redesign a website, landing page, portfolio, sales page, dashboard UI, pick a color palette, or add an eye-catching web animation or interaction.
---

# Website Building

Build pages that look premium and memorable, not template-generic. Default stack: a single self-contained HTML file (HTML + CSS + vanilla JS) for landing pages. For apps and dashboards, use **React + Tailwind + Framer Motion + lucide-react** (or match the user's existing stack if a project exists; check `package.json` first).

## Workflow

1. **Brief:** goal of the page (collect emails, sell, showcase, dashboard), audience, brand (logo, colors, fonts), content available, must-have sections, and one or two sites they like.
2. **Color system** (below), then a type scale, then the section outline.
3. Build mobile-first, then enhance for desktop. Run it locally and check it in a browser at 375 px and 1440 px. Take screenshots and fix anything broken before showing it.
4. Offer exactly one "wow" interaction from the effects list, if it suits the brand. Don't stack five.

## Color: two moods + one accent

- The first two colors set the **mood** (e.g. mandarin orange + forest green, onyx black + electric indigo, seal blue + navy).
- One **accent** gives personality and shows where to click (e.g. crest yellow, tropical mint, crimson pink). Use it for CTAs, links and key highlights only.
- Rough proportion: about 60% dominant, 30% secondary, 10% accent.
- Define colors as CSS variables (`--bg`, `--surface`, `--text`, `--muted`, `--accent`) and check text contrast (WCAG AA: 4.5:1 for body text).
- Support dark mode with `prefers-color-scheme` when it fits.

## Layout and UI patterns

- **Landing / lead-magnet page:** hero (one-line promise + visual + single CTA) → proof (logos, numbers, testimonials) → what you get (3 bullets) → how it works (3 steps) → objection FAQ → repeat CTA. One CTA goal per page.
- **Link-in-bio:** avatar, one-line positioning, 3–6 big buttons, the latest lead magnet on top.
- **Dashboard:** sidebar nav, stat cards (title, value, change ± with color), charts, activity list. Glass cards (`backdrop-filter: blur`, translucent surface, subtle border), soft shadows, rounded-2xl, hover lift (`whileHover={{ y: -5 }}`).
- **Bento grids** for feature sections. Big expressive type for headlines (mix a heavy grotesk with an italic serif for contrast).
- Make the brand world consistent across surfaces: same colors, fonts and tone as the social content (see world building in `content-strategy`).

## Motion and polish rules (Apple-style)

Apple publishes its design rules (the Human Interface Guidelines and its design talks), and they explain why a page "feels off":
- **Respond instantly.** Every tap or hover shows feedback within a frame; never make the user wait to see that something happened.
- **Interruptible motion.** The user can grab or reverse an animation mid-move; nothing locks input until it finishes.
- **Motion follows the gesture:** things move from where they were touched, with spring physics rather than fixed-duration easing.
- **Consistent spacing and a strict type scale.** Spacing on one grid, a handful of type sizes, clear hierarchy.
When reviewing a finished page, name the problem with these rules (spacing, type size, motion) instead of "it feels off".

## Interactive "wow" effects (pick one)

| Effect | How to build |
|---|---|
| Particle scatter | Sample an image/statue into ~50–90K points on canvas/WebGL (three.js `Points`); a cursor force pushes points away, springs return them |
| Blueprint reveal | Two stacked images; the cursor paints a radial mask (`mask-image` / canvas) that wipes the blueprint off to show the finished photo |
| Gravity page | On click, convert DOM elements to physics bodies (matter.js); they fall and can be thrown |
| Exploded view | Scroll-driven (GSAP ScrollTrigger) transforms separate product layers, then reassemble |
| Jelly scroll | Measure scroll velocity; apply `skewY`/`scaleY` proportional to velocity on cards, ease back to 0 |
| Page road | The page tilts flat in 3D (`perspective`, `rotateX`) and the camera "drives" over it on scroll |
| Flavor spin | Scroll rotates a product, swaps the label and transitions the page's CSS color variables |
| Photo tunnel | three.js camera flies down the z-axis through photo planes, accelerating to "warp" |
| Spiral gallery | Photos placed on a helix; drag rotates the group |
| Letter portal | The site sits inside a giant letter mask; scroll scales the mask up until it fills the screen |

Always: respect `prefers-reduced-motion` (show a static fallback), keep 60 fps (use transforms and opacity, `requestAnimationFrame`), lazy-load heavy libraries, and keep it working on touch devices.

## Quality checklist

- [ ] One clear goal and CTA above the fold, using the accent color
- [ ] Copy uses the hook rules: specific outcome, proof, simple words (`hook-writing`)
- [ ] Mobile layout checked at 375 px, no horizontal scroll
- [ ] Contrast AA, alt text on images, focus styles visible
- [ ] Lighthouse-friendly: compressed images, no unused heavy libraries
- [ ] Forms: validate input, show success state. Never send data anywhere the user didn't specify
- [ ] Opened in a real browser and screenshotted before handing over
