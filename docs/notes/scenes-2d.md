# 2D scenes: menus, HUD and dialogs

Owns: the parts every screen is made of. Layouts: `UIPart`, `UINode`, `UIKey`, `UIHandle` in `config/structures.toml`.

- A screen is a scene from the game's files: groups, pictures, texts and nested scenes, each with keys that give place, size, colour,
  picture or text at a time. It is read once and stays in memory. The screen is 1600 x 900 with 0 in the middle.
- A page takes its parts from the keys when it opens, one `UIPart_take_key` (0x7f8fb0) a key. A key changed before that shows; one
  changed while the page is open does not. Keys outlive the page: a change to one is still there at the next opening.
- A change to an open part goes to the part and its node: the node's `changed` says what, and `changed_below` is set on it and on every parent.
- Code finds parts by the hashes of their names (`UIScene_find` 0x803c20, `UIScene_find_text` 0x803fc0) and gets a handle: a
  count and a list, since a name can stand for several parts.
- `UIPart_play_animation` (0x7f7cf0) plays a named animation; `UIText_set` (0x8041b0) gives a text part another text by its hash.
- A text is either a string of its own or a reader of a string object that several parts share. A part joins the readers when its
  scene loads. A part without a node must not be joined: the next change of the string crashes.
- The texts of a language are one table, `g_text_table`: ids sorted, each with a place in one block of UTF-16. Buttons in a text are letters
  of the private use area (U+E0A0 to U+E116), drawn by the game's fonts.
- `TextTable_read` (0x802250) makes the table when its archive (`init`) is read. In the archive the table is u32 language, u32 count, 4 bytes
  of zeros, the entries, the texts. Languages: 0 en-US, 1 ja, 2 ko, 3 zh-CN, 4 zh-TW, 5 fr-CA, 6 es-US, 7 fr-FR, 8 es-ES, 9 en-GB, 10 de, 11 it, 12 nl.
  The code looks texts up in place, in dozens of functions.
- `UIInput_pressed` (0x7ffd00) says whether a button was just pressed; `UIFocus_choose_first` (0x7fc2f0) puts the focus on the first plate.

## Two looks

Every menu page exists twice: blue plates until Luigi has the Virtual Boo, the red screen after. A page's class is the same;
the parts differ. In the red look some labels are drawn twice, one over the other.
