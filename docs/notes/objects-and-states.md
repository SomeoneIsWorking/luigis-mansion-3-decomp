# Objects, states and time

Owns: how the program finds its objects, moves between states and steps its time. Layouts: `config/structures.toml`.

## Names

Names are kept as hashes: from 0xffffffff, `hash = hash * 33 + letter` for each letter. Component names (`cogLuigi`, `cogSpawner`,
`cogGhost`) and many object names are still in the program as text, so a hash can be turned back by hashing its read-only strings.

## Objects

- A handle is `generation << 17 | index`. `g_objects` holds 0x20000 pointers by index, then a u16 generation for each. A free slot
  holds a small number, not a pointer.
- An object's components lie inside it; its type says at which offset, by name hash.
- `cogSpawner_Spawn` (0x2e4980) makes a spawner create its object. `Luigi_object_handle` (0x356e90) gives Luigi's.
- `Entity_mark_for_deletion` (0x9501e0) puts an entity on a ring; `EntityManager_drain_deletions` (0x94b600) empties it, only inside
  `GameSimulation_step` (0x737780), 30 times a second. A front-end bundle unloaded at once (`FE_bundle_unload` 0x68dfc0,
  `Archive_Unload` 0x1e6f0) can therefore free what a waiting entity still uses, if more than one picture is drawn a step.

## States

- `g_game_state_manager` is a stack of states: the start screen, the level menu, play, pause. A change is a request put into the top state's
  heap, ordered by the state's id.
- The HUD, menus and dialogs have a smaller machine of their own: a state is three functions, enter, run and leave.
- The level menu the developers used is still there (`g_debug_level_menu`), with 272 levels in `g_levels`. The game starts in it
  when `g_start_in_level_menu` is set. Its boxes are drawn; the call that drew the names is gone.

## Time

- `FrameTimer_Update` (0x79f320): the step is 0.8 of the last step and 0.2 of the mean of the middle 7 of the last 11 frame
  times. A single long frame is left out of the mean, so its time is never stepped.
- `frame_limiter` (0x7a3e70) aims for `k_frame_ms`, 33.33, and waits at most `k_limiter_longest_ms`. Both are read every frame.
- `JobQueue_try_one` (0x7a91e0) answers 1 or 5 after it ran a job and 0 for empty queues; an even answer other than 0 means the first
  job waits for its group. `JobGroup_wait` (0x7a9b90) helps with jobs, then spins until the group's count is 0.
