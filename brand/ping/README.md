# Handoff: "Ping" mascot & Instagram avatar — Reel to Hire (@reeltohire)

## Overview
Final profile picture and mascot for Reel to Hire, a Hinglish explainer-reels channel (system design + tech interviews in 30 seconds). The mascot, **Ping**, is a terminal-headed bot-pup: a rounded screen-head with floppy ears and an antenna. Its face is a `▶_` prompt (play button + text cursor) — "watch reels" meets "write code". Ping is meant to be reused in reels (intros, corner badge, reactions).

## About the Design Files
Files here are **design references**. `assets/*.svg` are final, production-ready vector artwork and can be used directly. `Reel to Hire Avatar.dc.html` and `Ping Avatar Final.dc.html` are HTML exploration/presentation pages — don't ship those; recreate any UI (e.g. a brand page, animated intro) in the target environment (Remotion / React / Lottie / After Effects, etc.), using the SVG geometry below as the source of truth.

## Fidelity
**High-fidelity.** Colors, geometry and proportions are final.

## Artwork spec (1080×1080 canvas, viewBox `0 0 1080 1080`)
Background (avatar only): radial gradient, center (50%, 38%), radius 75%, `#1A2B4C` → `#0A1222`.

All mascot shapes sit inside a group `translate(0, 90)`. Coordinates below are pre-translate.

| Part | Shape | Geometry | Fill |
|---|---|---|---|
| Left ear | rect | x230 y360 w110 h260 rx55, `rotate(15 285 360)` | `#C3CEDD` |
| Right ear | rect | x740 y360 w110 h260 rx55, `rotate(-15 795 360)` | `#C3CEDD` |
| Antenna stem | rect | x528 y210 w24 h100 | `#EEF2F7` |
| Antenna tip | circle | cx540 cy205 r32 | `#38BDF8` |
| Head | rect | x300 y300 w480 h420 rx120 | `#EEF2F7` |
| Screen | rect | x350 y360 w380 h280 rx64 | `#0B1324` |
| ▶ eye | polygon | 432,452 · 432,540 · 505,496; stroke same color, width 20, linejoin round | `#38BDF8` |
| _ cursor | rect | x570 y518 w100 h32 rx8 | `#FFFFFF` |

Draw order = table order (ears and antenna behind head). The whole mark fits inside the central circle (Instagram crop) with margin; verified legible at 110px and 44px.

## Design Tokens
- `navy-900` #0A1222 — base / background outer
- `navy-700` #1A2B4C — background center glow
- `screen` #0B1324 — face screen
- `bot-body` #EEF2F7
- `bot-ear` #C3CEDD
- `cyan` #38BDF8 — the only accent (▶ and antenna tip)
- `white` #FFFFFF — cursor
- Brand typeface (presentation pages only): Space Grotesk 400/500/700; display: Unbounded 800/900. The avatar itself has no text.

## Interactions & Behavior (for reels use — suggested, not yet designed)
- Cursor blink: `_` opacity 1 ↔ 0, step timing, ~530ms on / 530ms off.
- Ear flick: ears rotate ±6° from their resting angle, 180ms ease-out, pivot at ear top (285,360 / 795,360).
- Expressions can be made by swapping the screen face content (e.g. `?`, `!`, `…`, `✓`) while keeping body constant. Ask the designer for an expression sheet before improvising.

## Assets
- `assets/ping-avatar-1080.svg` — final avatar (upload this or the PNG to Instagram)
- `assets/ping-avatar-1080.png` — 1080×1080 raster
- `assets/ping-avatar-320.png` — small preview
- `assets/ping-mascot-transparent.svg` / `-1080.png` — mascot only, transparent background, for reels overlays

## Files
- `Ping Avatar Final.dc.html` — final presentation (avatar, feed previews, palette)
- `Reel to Hire Avatar.dc.html` — full exploration history; final pick is option **4a**
