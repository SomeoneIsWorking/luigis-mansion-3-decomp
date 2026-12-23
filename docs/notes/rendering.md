# Rendering and cameras

Owns: the camera, the anti-aliasing shift and the skinning jobs.

- `RenderCamera_Update` (0x67b130) runs for every camera; the main scene's has `is_main_scene` set. Its matrices are laid out as `RenderCamera`.
- `TAA_jitter` (0x442a40) gives the frame's shift from a table of 8, in steps of a 1920 x 1080 picture whatever the real size.
- Every skinned mesh is moved by a job on the processor, reached only through a vtable: `SkinJob` (0x5ae930), `SkinJob_aabb` (0x4dae80),
  `SkinJob_morph` (0x4dffd0), and for Gooigi's soft body `SkinJob_ffd` (0x5f24f0) and `SkinJob_ffd_aabb` (0x520aa0), which bend the mesh with a
  4x4x4 Bezier lattice.
- `NISCamera_evaluate` (0x7a5f30) is the camera of an animated cutscene.
- `screen_aspect` (0x67be0) gives the picture's shape and sets the screen settings up on its first call.
