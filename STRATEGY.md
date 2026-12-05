# Strategy — Draw the Cutest Puppy

The judge picks the cuter image at first glance, so the whole design
is built around one instant read: a puppy face, nothing else.

- **One giant head, nothing to decode.** The cream head is a 600 px
  circle in a 1024 px frame — over half the picture — so the judge
  sees "puppy" in the first fraction of a second, with no body, paws
  or scenery competing for attention.
- **Every classic cute cue, stacked.** Oversized round eyes with two
  white highlights each, long brown floppy ears drooping beside the
  face, a small black nose, a tiny pink tongue peeking out, pink
  cheek blush, a light-brown forehead patch and a small red bow.
  Each cue is a familiar puppy signal on its own; together they
  leave no doubt about what the animal is or how it should feel.
- **Soft, warm, high-contrast palette.** Cream face on a pale blue
  disc, dark eyes and nose for contrast, warm brown ears framing
  the face. Flat colours with smooth 2x-supersampled edges keep the
  image clean at any size and tiny in bytes (about 30 KB, far under
  the 1 MiB gate).
- **Drawn, not traced.** Everything is analytic geometry in pure
  Python standard library — circles, ellipses and polygons into a
  pixel buffer, hand-encoded PNG. No photo, no copied artwork, no
  network, no third-party modules, so the entry is fully original
  and runs identically in the grading sandbox.
