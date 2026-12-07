# NMC Fixed

NMC Fixed 1.2 is the original Nobody May Cry mod for the Steam edition of Kingdom Hearts II Final Mix, with repairs from the story campaign through the ending and postgame. It keeps the original title art.

## what's fixed

- The Summit duel in Land of Dragons gives you control when you arrive from the Ridge. Winning the fight lets you continue the second visit.
- The late-game repairs cover Lexaeus, Larxene, Marluxia’s Doom counter, Neverland progression, Traverse Town and the Holo-Archive. Betwixt and Between awards Awakened alongside Bond of Flame. The castle ascent grants its reward.
- The castle encounters restore PS2 resistance rules, Roxas’s Xemnas I appearance and the one-HP finish for story and Data Final Xemnas. The dragon and armored fights, final battle, shortened ending, pause-to-skip and ending report are repaired.
- In postgame, the Cavern of Remembrance Necromancer has its missing motions. The five Absent Silhouette books record wins and unlock their Data fights. Level-one Data Marluxia gets the corrected Doom count. Three Mushroom XIII encounters recover their spawns or mission scripts.
- New Game offers Beginner, Standard, Critical and Less Than Nothing. Xion Knows Best, Xion Always Cries and character switching require the separate Xion packs. This edition plays as Roxas.

## install

1. In OpenKH Mods Manager, choose KH2 and add this repository using `dexedrne/NMC-Fixed`.
2. Open a terminal in the downloaded mod folder. On Windows run `py -3 tools/build-rmc.py "D:\Games\KINGDOM HEARTS -HD 1.5+2.5 ReMIX-"`. On Linux run `python3 tools/build-rmc.py "/path/to/KH collection"`. Substitute your install directory or an OpenKH KH2 extraction. Run it once and wait for the 258 verified assets.
3. Enable **NMC Fixed**, disable any separate copy of Nobody May Cry, then build and launch through Mods Manager.

## settings

At New Game / Load, press **R1 / RB** or **F2**. In the field, hold **L3** or **Shift** while opening the camp menu. You can also open **NMC Fixed** at a save point.

| Setting | Choices |
| --- | --- |
| Cheats | Infinite HP, Infinite MP and Infinite Drive. EXP and drop rate each support 1×, 2×, 3×, 5× and 10×. |
| Gameplay | Tutorial fight HP, player names in menus or all text, and difficulty labels on saves. |
| Display | Show or hide the title credit after restarting. |
| Controller | View bindings in the menu. Use Steam Input to remap them. |

For more control, edit `dll/rmc.ini` and restart. Under `[gameplay]`, `ps2_castle`, `ps2_final_one_hp` and `ending_pause` can each be switched off. The other sections cover camera distance, difficulty and damage multipliers, gravity, Anti Form, Drive growth and limits, shortcuts, retry, save-point recovery, shops, world travel, debug controls and memory settings.

## moving a PS2 save over

Played the PS2 version in PCSX2? [kh2fm-save-converter](https://github.com/dexedrne/kh2fm-save-converter) copies a Final Mix campaign from your memory card into a free Load Game slot of the Steam save. Use its `--nmc-rmc` option for a save from the PS2 version of the mod, so Light & Dark and its off-hand keyblade carry over correctly.

## more kingdom hearts stuff

- [Friends May Cry](https://dexedrne.github.io/friends-may-cry/) adds Xion and Axel’s movesets, campaign character switching in Friends Are Everything, and Arena Practice and Network Versus. [Windows Arena Preview 49](https://github.com/dexedrne/dexedrne.github.io/releases/tag/v0.1.6-preview.49)
- [Roxas May Cry](https://github.com/dexedrne/roxas-may-cry): the Roxas campaign played to the end, built on your PC from your own game files
- [Nobody May Cry: Recompiled](https://github.com/dexedrne/nmc-recomp): the game and the mod recompiled to run natively on iPhone, macOS and Linux
- [nmc-decomposed](https://github.com/dexedrne/nmc-decomposed): the mod as readable patches, rebuilt from your own copy of the game
- [kh2fm-save-converter](https://github.com/dexedrne/kh2fm-save-converter): bring a PS2 (PCSX2) Final Mix save into the Steam version
- [358/2 Days on iPhone](https://github.com/dexedrne/khdays-port/tree/ios) (work in progress): the [native Days PC port](https://github.com/dexedrne/khdays-port) on iPhone and iPad, with single-screen play, touch, and controller support
