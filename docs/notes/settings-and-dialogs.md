# Settings, the co-op dialog and the Guide

Owns: what the menu classes do. The parts they move: [scenes-2d.md](scenes-2d.md).

## The Settings list

- `SettingsList_open` (0x1629e0) opens it; five functions run its states (0x161630 opening, 0x161820 open, 0x161f50 and 0x162150 while a page
  is over it, 0x1623d0 closing). `SettingsList_move` (0x161ab0) takes the stick, `SettingsList_event` (0x161be0) a press.
- Four classes derive from it, one a look and place. Each says how its plates stand and whether the third is missing.
- The third plate is a switch, E. Gadd's hints. It is there once he has given them (`UserProfileManager.hints_given`). While the list is open
  the game writes On or Off into it every frame.

## Settings pages

- `SettingsPage_open` (0xa7440) belongs to the base class. Four classes derive from it and replace the same functions; the one that fills row n
  is at +256 of the table (`SettingsPage_vtable`), those for its values, sounds and closing follow.
- `SettingsPage_fill_row` (0xa9510) sets three texts, their hashes taken from a table by the kind of page. A page has three rows; the
  scene has no fourth.
- The Controls page: `ControlsPage_enter` 0xa4a20, `ControlsPage_run` 0xa4be0, `ControlsPage_move` 0xa4ef0, `ControlsPage_event` 0xa5160,
  `ControlsPage_refresh` 0xa5480, `ControlsPage_close` 0xa49d0. `ControlsPage_fill_a` 0xa7c80 and `ControlsPage_fill_b` 0xb5840 fill it.
  Its scene has one layout for each kind of controller; the first refresh finds which one is shown.

## The co-op dialog

- `CoopDialog_open` 0xa38a0, `CoopDialog_run` 0xa19c0 each frame, `CoopDialog_event` 0xa1df0 for a press.
- The answer starts the system's controller screen (`start_controller_support` 0x690ab0) on a thread of its own (0xb5c950), which looks only
  at whether it succeeded. Told that all is well with a controller missing, the game opens the screen again at once, without end.

## The HUD

`HUD_show` (0xcf8f0) runs at a level's start and when the pause menu closes, `HUD_put_away` (0xcf9d0) when it opens. Until the save's
`hud_unlocked` is set both go to `HUD.prologue_state`, which shows nothing.

## The Guide

The pause menu's Guide is the console's web browser on a document of the game's package:
`htmlcontents.htdocs/html/<language>/index.html?ctrl=<n>&flags=<10 bits>`, or `tower.html` from the ScareScraper. The bits, lowest
first, are what the player has met: the owner, King Boo, the vacuum, the Dark-Light, E. Gadd, the plunger, Gooigi, the ScareScraper, the
shop, the TV.
