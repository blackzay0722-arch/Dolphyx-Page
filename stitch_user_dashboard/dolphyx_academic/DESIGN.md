---
name: Dolphyx Academic
colors:
  surface: '#faf8ff'
  surface-dim: '#d8d9e4'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3fe'
  surface-container: '#ecedf8'
  surface-container-high: '#e6e7f2'
  surface-container-highest: '#e1e2ed'
  on-surface: '#191b23'
  on-surface-variant: '#424754'
  inverse-surface: '#2e3038'
  inverse-on-surface: '#eff0fb'
  outline: '#727786'
  outline-variant: '#c2c6d7'
  surface-tint: '#0059c7'
  primary: '#0055c0'
  on-primary: '#ffffff'
  primary-container: '#136dec'
  on-primary-container: '#fbf9ff'
  inverse-primary: '#afc6ff'
  secondary: '#5e5e63'
  on-secondary: '#ffffff'
  secondary-container: '#e0dfe4'
  on-secondary-container: '#626267'
  tertiary: '#9c3d00'
  on-tertiary: '#ffffff'
  tertiary-container: '#c44e00'
  on-tertiary-container: '#fff9f8'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d9e2ff'
  primary-fixed-dim: '#afc6ff'
  on-primary-fixed: '#001944'
  on-primary-fixed-variant: '#004299'
  secondary-fixed: '#e3e2e7'
  secondary-fixed-dim: '#c7c6cb'
  on-secondary-fixed: '#1a1b1f'
  on-secondary-fixed-variant: '#46464b'
  tertiary-fixed: '#ffdbcc'
  tertiary-fixed-dim: '#ffb695'
  on-tertiary-fixed: '#351000'
  on-tertiary-fixed-variant: '#7c2e00'
  background: '#faf8ff'
  on-background: '#191b23'
  surface-variant: '#e1e2ed'
typography:
  display-2xl:
    fontFamily: League Spartan
    fontSize: 96px
    fontWeight: '700'
    lineHeight: '1.05'
    letterSpacing: -0.04em
  display-xl:
    fontFamily: League Spartan
    fontSize: 72px
    fontWeight: '700'
    lineHeight: '1.1'
    letterSpacing: -0.03em
  headline-lg:
    fontFamily: League Spartan
    fontSize: 48px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  body-xl:
    fontFamily: League Spartan
    fontSize: 20px
    fontWeight: '500'
    lineHeight: '1.6'
  body-md:
    fontFamily: League Spartan
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-sm:
    fontFamily: League Spartan
    fontSize: 12px
    fontWeight: '600'
    letterSpacing: 0.05em
rounded:
  sm: 0.5rem
  DEFAULT: 1rem
  md: 1.5rem
  lg: 2rem
  xl: 3rem
  full: 9999px
spacing:
  container-max: 980px
  section-padding-y: 6rem
  gutter: 1.5rem
  stack-lg: 2.5rem
  stack-md: 1.5rem
  stack-sm: 0.75rem
---

## Brand & Style
The brand personality is **sophisticated, academic, and hyper-modern**, targeting educators and students who value efficiency and technological prestige. The UI evokes a sense of "premium clarity"—a hybrid of **Corporate Modern** and **Glassmorphism**. 

The aesthetic draws heavy inspiration from high-end consumer electronics interfaces: ultra-wide layouts, airy whitespace, and subtle depth created through semi-transparent materials. It feels reliable yet cutting-edge, moving away from traditional "playful" education apps toward a professional toolset for curriculum engineering.

## Colors
The palette is rooted in a "Pure Light" foundation. The **Primary Blue (#136dec)** is used sparingly but vibrantly for calls to action and interactive highlights. 

- **Neutral Base:** Uses a specific off-white (`#fbfbfd`) instead of pure white to reduce eye strain and enhance the "premium hardware" feel.
- **Grayscale:** Primary text uses a deep charcoal (`#1d1d1f`) rather than black to maintain softness, while secondary text uses a neutral gray (`#86868b`) for clear hierarchy.
- **Dark Mode:** A true black (`#000000`) background provides high-contrast environments for focus-heavy tasks, utilizing elevation through deep gray cards (`#1d1d1f`).

## Typography
The system relies exclusively on **League Spartan**, utilizing its geometric precision and wide range of weights to create hierarchy. 

- **Display Typography:** Massive font sizes (up to 96px) with tight tracking and leading create an editorial, high-impact feel.
- **Body & Content:** Focuses on medium weights (500) for better legibility on high-resolution screens. 
- **Labels:** Uses uppercase tracking and bold weights for technical metadata and category tags.

## Layout & Spacing
The layout follows a **Fixed Center-Column** model with a max-width of 980px, creating a focused "reading lane" reminiscent of Apple’s product pages. 

- **Vertical Rhythm:** Generous section padding (96px) ensures clear separation between distinct value propositions.
- **Grids:** Feature sections use a hybrid bento-grid approach (4-column/2-column splits) to group related concepts.
- **Margins:** 1.5rem gutters maintain breathing room within cards and complex UI blocks.

## Elevation & Depth
Depth is established through **Glassmorphism** and **Tonal Layering** rather than heavy shadows.

- **Navigation:** The global header uses a high-saturation backdrop blur (20px) and 80% opacity background to float above content.
- **Surface Tiering:** Backgrounds are `#fbfbfd`, while primary cards use pure `#ffffff`.
- **Shadows:** Only reserved for the most important interactive elements (like the main app preview) using `shadow-2xl` (large blur radius, low opacity) to suggest a physical object resting on the surface.

## Shapes
The design utilizes a **high-radius, pill-centric language**.

- **Primary Buttons:** Always use `rounded-full` (pill-shaped) to appear friendly and approachable.
- **Content Cards:** Use `3xl` (2rem / 32px) corner radii to soften the high-density information layout.
- **Interactive Blips:** Small badges and indicators use `rounded-full` for a consistent geometric theme.

## Components

- **Buttons:** 
  - *Primary:* Pill-shaped, Primary Blue background, white text. Includes a subtle hover scale effect (105%) and active scale-down (95%).
  - *Secondary:* Text-only with an icon (Material Symbol). Features a horizontal translation on hover to indicate momentum.
- **Cards:** Defined by `3xl` rounded corners and subtle `1px` borders (`gray-200`). Feature cards include an "internal glow" or glass-overlay for metadata.
- **Badges/Chips:** Compact, uppercase labels used for "New Release" notifications. Typically use a light gray background with secondary text.
- **Glass Panel:** A specific component for navigation and overlays using `backdrop-filter: blur(20px)` and a subtle bottom border for definition.
- **Input Fields (Systemic):** Should follow the card styling—large radii, light background fills, and clear focus states using the Primary Blue color.