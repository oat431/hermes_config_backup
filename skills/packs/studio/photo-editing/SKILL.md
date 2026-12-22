---
name: photo-editing
description: "Use when editing, retouching, judging or exporting a photo: light, colour, skin, removals, crop, look, file format."
version: 1.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [photo, editing, retouching, colour, export]
    related_skills: [lightcraft-mcp, photocraft-mcp]
---

# Photo Editing

The craft, whatever the program. To operate the programs, load `lightcraft-mcp` (light, colour, whole picture) or `photocraft-mcp` (layers, pixels).

## Before touching anything

1. **Look at the picture first.** Name what it is about in one sentence. Every step has to serve that.
2. Ask only what is open: where will it be used, and natural or a deliberate look? Natural is the default.
3. **What file is it?** It decides how far one can go.

| File | Room to edit |
|---|---|
| RAW, DNG, ProRAW | Wide. Blown skies often come back; white balance is free |
| 16-bit TIFF, PSD | Good |
| HEIC | A little more than JPEG |
| JPEG from a phone | Narrow. Already sharpened and denoised; strong shadows and skies show bands |
| Picture from a chat app | Almost none. Ask for the original |

## The order

**Light, then colour, then effects, then detail.** Each step stands on the one before.

| Step | What | Watch for |
|---|---|---|
| 1. Crop and straighten | Horizon, edges, what distracts at the border | Keep the original ratio unless there is a reason |
| 2. Light | Exposure, highlights, shadows, whites, blacks, then the curve | Clipping: pure white or black without detail |
| 3. White balance | Neutral first, on something that is grey in reality | Warm evening light is not a mistake |
| 4. Colour | Vibrance before saturation; single colours in the mixer; grading last | Orange skin, neon green |
| 5. Local | Sky, subject, one dark corner | Halos along the edge of the mask |
| 6. Retouch | Remove what distracts | See below |
| 7. Effects | Texture, clarity, dehaze, vignette, grain | Crunchy skin, a visible dark ring |
| 8. Detail | Noise, sharpening | Judge at 100% |

Why this order: colour changes with brightness, so a colour set on broken light has to be done again.

## Starting points

Values for a slider range of -100 to 100. They are a first try, then the eye decides.

| Goal | Start |
|---|---|
| Natural portrait, indoors | highlights -80, shadows +35, whites -10, blacks +15, contrast +8, vibrance +15, texture +6, clarity +5, light vignette -18 |
| Blown sky | highlights -60 to -80 first; exposure only if the whole picture is too bright; then a sky mask |
| Flat travel photo | contrast from whites and blacks, vibrance +10, a little warmth |
| Yellow indoor light | temperature down until white looks white, then tint |
| Haze | dehaze +10 to +20; negative dehaze makes mist on purpose |
| Deliberate film look | split colour in shadows and highlights; say it is a look |

On a phone JPEG stay above highlights -80 and use very little dehaze.

## Retouching: which tool

| Problem | Tool | Why |
|---|---|---|
| Dust, spot, small litter | Spot healing | Finds a source by itself and matches the tone |
| Spot near an edge, or a pattern that must continue | Healing brush | You choose the source |
| Exact copy of a texture, or up to a hard edge | Clone stamp | Copies without blending; edges stay sharp |
| A larger area with similar surroundings | Patch | Moves a whole region |
| A person or object in the background | Remove, or content-aware fill | Builds new background; look at repeats |
| Red eyes | Red-eye tool | |
| Face looks flat | Dodge and burn, low strength | Shapes light, keeps skin |

Heal before clone. Work on an **own empty layer**, so everything can be taken back.

## People

- Skin keeps its texture. Remove what is gone next week (a spot), keep what belongs to the person (moles, scars, lines), unless they want it changed.
- **No reshaping** of bodies or faces.
- **No invented scene with a real person:** not at a place, with people, or doing something that did not happen. Offer a drawing or an obviously made-up scene without them.
- Removing a stranger from the background is fine for private use. Say that the picture no longer shows what was there.
- Documents, evidence, news and product photos for a sale stay true. Only light, colour and crop.
- Pictures of friends or children are published only with a yes from the person or a parent.

## Judging an edit

Compare before and after at the same size, then answer honestly:

- [ ] Is detail lost in white or black that the original had?
- [ ] Halos around trees, roofs, hair?
- [ ] Does skin look like skin?
- [ ] Is white white, and is the colour cast wanted?
- [ ] Sharpening visible as white lines at 100%?
- [ ] Repeats where something was removed?
- [ ] Does it look better, or only stronger? Halve the edit and look again.

Name what works, what doesn't, and one next step. "It is fine as it was" is a valid result.

## Export

| For | Format | Size and quality |
|---|---|---|
| Chat, social | JPEG, sRGB | Long edge 2048, quality 85 |
| Web page | WebP or AVIF, with JPEG if old browsers matter | As large as shown, twice that for sharp screens |
| Print | TIFF, or JPEG at 95 | 300 pixels per inch at the final size; ask the print shop for the profile |
| Further editing | Layered file of the program, PSD, or 16-bit TIFF | Full size |
| Text, screenshots | PNG | |

- **Strip the location** before anything goes public. Phone photos carry the coordinates of home.
- The original is never overwritten. Export to a new file name.

## Report

Path of the result, what was changed in the order above, what was removed from the picture, and what was not checked. A look worth keeping gets a name and is saved as a preset; a lasting lesson can become a note in the vault, after asking where.
