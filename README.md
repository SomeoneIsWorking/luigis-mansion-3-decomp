# Luigi's Mansion 3 decomp

Reverse engineering of **Luigi's Mansion 3** (Nintendo Switch, update 1.4.0): a symbol map, structure layouts, notes on how the
game works, and the tool that counts them. No matched C yet.

[Luigi's Mansion 3 Revamped](https://github.com/SomeoneIsWorking/hotel-luigi) uses this repository as a submodule. Where
[Hotel Luigi](https://github.com/Zexyen/Hotel-Luigi) names a function, its name is used.

## Bring your own game

No game bytes are committed here, and no code lifted from the game. The tool reads the `main` module of the player's own copy, unpacked as
`main.elf` and identified in [docs/prior-art.md](docs/prior-art.md).

## Progress

| module | functions | in matched C | named | described by a note |
|---|---|---|---|---|
| `main` | 50,258 | 0 (0%) | 71 (0.1413%) | 57 (0.1134%) |

## Layout

| path | what |
|---|---|
| `config/symbols/main.txt` | the symbol map: name, address in `main`, type, note (splat's `symbol_addrs` format) |
| `config/structures.toml` | sizes and field offsets of the game's structures |
| `config/images.toml` | the module's sections, for tools that make constants from the map |
| `docs/notes/` | how the game works, per subsystem |
| `docs/re-frontier.md` | the ordered RE evidence chain |
| `docs/prior-art.md` | other work on this build |
| `tools/progress.py` | counts the Progress section: `uv run --frozen python tools/progress.py <main.elf> --write` |

Licence: MIT. Built with AI assistance (Claude and other LLMs). Not affiliated with Nintendo or Next Level Games.
