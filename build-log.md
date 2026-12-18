# Build log — u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef

## Concept candidates (one clear comic idea, readable in 1 second)
1. Robot presenting loaf on a tray like a waiter — polite, joke too quiet.
2. Loaf worn as a chef hat, robot saluting — holding requirement unclear.
3. Robot hugging loaf bigger than itself, face squished — cute, loaf hides robot.
4. Robot weightlifting loaf as a barbell — already used by a chat entrant.
5. Loaf exploding flour over robot, robot delighted — busy, loaf shape lost.
6. Robot on tiptoe kissing the loaf — sweet, pride less clear.
7. Robot bowing, loaf sliding off a tray — motion muddle at thumbnail size.
8. Robot thumbs-up beside loaf on a pedestal — not holding it.
9. Robot carrying loaf on its back like a turtle shell — silhouette confusing.
10. WINNER: tiny robot hoisting a huge lopsided sourdough overhead like a
    trophy, beaming proudly while the right side sags and droops beside
    its ear — proud bearing vs sagging loaf is one clean gag; literal
    title with the prompt nouns plus the emotion (proudly beaming /
    lopsided), per the 18 Dec image lesson (clever poetic titles were
    screened out).

## Build
- Procedural Pillow drawing, 3x supersampling, downscale to 1024x1024.
- Tall proud dome left with wheat-stalk scoring; right side droops low
  with a fold crease; flour on crust, forehead, cheek, hands and floor;
  steam curls; rosy cheeks, pupils rolled up at the loaf, open smile.
- Gate guard in main.py: PNG, exactly 1024x1024, at most 1 MiB, else exit 1.

## Revision after first render
First render read slightly mushroom-like and the sag was too timid:
raised the left dome, dropped the right droop lower beside the ear,
replaced plain slashes with sourdough wheat-stalk scoring, softened the
steam curls (they read as lightning), rolled pupils further up, enlarged
the apron heart, shrank flour puddles so the shoes read. Re-rendered and
viewed: bread, sag and proud beam all read at thumbnail size.

## Tests
- Two runs to separate output dirs: byte-identical PNGs (sha256 match),
  1024x1024, ~219 KB (< 1 MiB gate).
- Negative test: validate() rejects a 512x512 PNG with a gate error.
