# Archives and textures

Owns: how textures lie in the game's archives. Read from `init`, `global` and the level archives of the RomFS.

- An archive is `<name>.dict` with `<name>.data`; the update adds `<name>.patch`. The `.data` holds zlib streams one after the other, and
  the `.dict` says where.
- One stream is a table of chunks, 12 bytes each: u16 kind, u16 flags, u32 size, u32 place. A texture is two of them in a row:
  0xb501, its 16-byte header, and 0xb502, its texels with all levels. The places count in two other streams.
- The texture header: u32 hash, u16 width, u16 height, u16 depth, u8 levels in the high half of the byte at 11, u8 format at 12, u8 at 13, then `1a 2c`.
- Formats seen: 0x19 is ASTC 4x4 sRGB, and the other ASTC block sizes follow in the console's order (0x1d is 6x6, 0x1e is 8x5).
- Texels are in the console's block-linear order.
- The pictures of the menus and prompts are in `global`; `init` has those needed before it is read. A level archive can have a smaller copy of its
  own of a picture.
