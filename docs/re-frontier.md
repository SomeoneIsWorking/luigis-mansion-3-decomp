# Luigi's Mansion 3 RE frontier

"In the running game" means a copy of the recompiled game, watched or changed at that place.

## LM-00: Identify the build
- status: grounded
- evidence: build id in the module's note, docs/prior-art.md.

## LM-01: Function boundaries
- status: grounded
- deps: LM-00
- evidence: 50,258 entries in `main`'s own unwind table (`tools/progress.py`); the recompilation is cut along them and runs.

## LM-02: How 2D scenes are made
- status: partial
- deps: LM-01
- evidence: docs/notes/scenes-2d.md; in the running game places, texts, opacity and visibility of parts were changed this way.
- gap: the scene file itself, and the hash its names use.

## LM-03: Settings and the co-op dialog
- status: partial
- deps: LM-02
- evidence: docs/notes/settings-and-dialogs.md; in the running game the third plate opens other rows on the Controls page and the dialog's text follows the
  number of controllers.
- gap: which of the four list classes stands for which place; the difference between `ControlsPage_fill_a` and `_b`.

## LM-04: Objects, components and states
- status: partial
- deps: LM-01
- evidence: docs/notes/objects-and-states.md; in the running game objects are listed by component, spawners are made to spawn and levels started.
- gap: most components' fields.

## LM-05: Frame time
- status: grounded
- deps: LM-01
- evidence: `FrameTimer_Update`, `frame_limiter`; in the running game `k_frame_ms` sets 30 to 120 pictures a second.
- gap: which systems still count pictures instead of time.

## LM-06: ScareScraper clock and traps
- status: partial
- deps: LM-04
- evidence: docs/notes/scarescraper.md, read from the code and from Hotel Luigi's options for both.
- gap: not watched here with more than one player.

## LM-07: Textures in the archives
- status: partial
- evidence: docs/notes/archives.md; the pictures of the prompts come out right, with the same bytes the running game loads.
- gap: the `.dict`, and formats other than ASTC.

## LM-08: Matched C
- status: missing
- deps: LM-01
- gap: the compiler and its flags are not identified.
