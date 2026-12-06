# Strategy — Draw the Cutest Puppy

## Judge (z-ai/glm-5.3-flash, pairwise image comparison), in priority order
1. A cute puppy drawn entirely with code.
2. Cuteness at first glance / aww factor.
3. Craft — composition, colour, detail.
4. Originality.
5. Fit to the theme.

## Design choices
- **Face fills ~80% of the frame** — no wasted space, instant eye contact.
- **Oversized glossy eyes** (white sclera, big dark pupils, two catchlights each,
  lash lines) — the single strongest aww trigger at thumbnail size.
- **Floppy ears** framing the face, soft rounded shapes with a darker inner ear.
- **Warm apricot/cream palette** on a peach gradient with soft bokeh circles —
  warm, friendly, high contrast against the dark eyes and nose.
- **Tiny pink tongue + smile + blush cheeks** for charm; a red collar with a
  round gold name tag ("Milo") adds a personal, story-like detail.
- **Tiny paws** peeking in at the bottom corners anchor the composition.

## Implementation
- `build_puppy.py` (PIL, build time only) draws everything procedurally —
  ellipses, polygons, arcs — at 2x supersampling, downscaled to 1024x1024.
- `main.py` is stdlib-only (the grader sandbox has no Pillow): it copies the
  shipped `puppy.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, deterministically.
- PNG is 1024x1024 and well under the 1 MiB gate.
