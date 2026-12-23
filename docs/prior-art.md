# Prior art

Target: Luigi's Mansion 3 (`0100DCA0064A6000`), update 1.4.0 (v327680). `main` has build id
`79e5950ffa85acf63e28c9aec051eac27d6f7f8d`; as Hotel Luigi's setup unpacks it (`main.elf`) its SHA-256 is
`70fd3c51244f995b055546e34ae9fcfda902de8c8be351323dd084e74d68f3b6`. Searched 2026-12-23.

| project | URL | kind | licence | build match | what may be taken |
|---|---|---|---|---|---|
| Hotel Luigi | https://github.com/Zexyen/Hotel-Luigi | static recompilation to a PC program | GPL-3.0 | this build, checked by its setup | names and facts of the functions it replaces, in new words; no code. Where it names something its name is used here |
| Hotel Luigi, the fork behind this repository | https://github.com/SomeoneIsWorking/hotel-luigi-recomp | the same, with menus and prompts of its own | GPL-3.0 | this build | names and facts, as above |
| thebigredder/lm3-recomp | https://github.com/thebigredder/lm3-recomp | static recompilation for Linux and macOS | GPL-3.0 | its text says 1.4.0 and also 1.3.0; not checked | evidence only; keeps no list of game addresses |
| linuxer32/lm3-recomp | https://github.com/linuxer32/lm3-recomp | an experimental recompilation pipeline | MIT or Apache-2.0 | not stated | nothing about the game's functions found |
| Switch Toolbox | https://github.com/KillzXGaming/Switch-Toolbox | reads the game's archives, models and textures (`FileFormats/NLG/LM3`) | GPL-3.0 | file formats, not the program | evidence only; not read for [archives.md](notes/archives.md) |
| LM3Toolkit | https://github.com/efimandreev0/LM3Toolkit | unpacks archives and texts | none | file formats | evidence only |

No decompilation and no symbol map of the game was found. The module exports 34 names, nearly all of the C library.
