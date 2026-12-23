# The ScareScraper

Owns: the floor's clock and the traps. The program calls the mode "TeamTerror".

- `g_scarescraper_floor` points to one manager a floor, 0 outside the mode. Its clock starts at 300, 120 or 600 seconds by the kind of
  floor (`k_scarescraper_floor_seconds`).
- `ScareScraperFloor_update` (0x6a6f90) counts it down, on the host only. When the whole seconds change they are copied to
  `cogNetGameRules`, which is sent to the other consoles and moves the HUD's clock, the warnings and the time's end.
- `cogNetGameRules.seconds_passed` times the floor's events. It is sent in 11 bits, so it wraps after 2048 seconds.
- The trick door, the pull trap and the searchable trap hold a player for `trap_release_seconds` (0x3a65d0). The mimic chest holds its victim in state
  7 until the struggle is won: `GrabComponent_set_state` (0x201600) with state 8. `MimicChest_may_spit` (0x207920) then lets go.
