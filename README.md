# Q\*bert for the SAM Coupé

A version of the 1982 arcade game for the SAM Coupé, by Lightning Studios, 2026. It runs on a 256K or 512K machine, for one player or two taking turns.

![Loading screen](images/loading-screen.png)

**[Download the disk image](qbert.dsk)** · **[Read the instructions (PDF)](qbert-instructions.pdf)**

## Pictures

<p>
<img src="images/title-page.png" width="49%" alt="Title page">
<img src="images/level-1.png" width="49%" alt="Level 1">
<img src="images/level-2.png" width="49%" alt="Level 2">
<img src="images/disc-ride.png" width="49%" alt="Q*bert riding a disc">
</p>

## What's in it

- Nine levels of four rounds, with the arcade's tile colours, disc positions and enemy order
- Coily, Ugg, Wrongway, Slick and Sam, the red and purple balls, and the green ball that freezes them all
- Speech, tunes and sound effects based on the arcade machine
- One or two players, with coins and credits
- Keyboard or joystick, and keys you can redefine
- A demonstration game, how to play pages and a high score table

## Loading

**On an emulator:** open `qbert.dsk` in [SimCoupe](https://github.com/simonowen/simcoupe) and start the machine.

**On a real SAM Coupé:** write `qbert.dsk` to a floppy with a tool such as [SAMdisk](https://github.com/simonowen/samdisk), or use a drive emulator that takes disk images. Put the disk in drive 1, then press **F9**, or type `BOOT` and press **RETURN**.

The Lightning Studios intro plays first, then the loading screen appears. When PRESS ANY KEY flashes, press a key to reach the title page.

## Playing

Press **6** to insert a coin, then **1** or **2** to start. A two-player game takes two coins.

Hop Q\*bert around the pyramid until every cube matches the one under CHANGE TO. Do not jump off the edge unless there is a disc to land on. Anything green is safe to catch, and everything else costs a life.

| Jump | Player 1 | Player 2 | Joystick |
| --- | --- | --- | --- |
| Up-left | Q | U | Left |
| Up-right | W | I | Up |
| Down-left | A | J | Down |
| Down-right | S | K | Right |

| Other keys | |
| --- | --- |
| P | Pause |
| ESC | Quit to the title page |
| SPACE | Enter your initials |
| K | Redefine the keys, from the title page |

![Who is who](images/who-is-who.png)

Scoring, levels and tips are in the [instructions](qbert-instructions.pdf).

## Building it

The Z80 source is in [`source`](source). It needs Python 3 and [pyz80](https://github.com/simonowen/pyz80):

```
cd source
sh build.sh
```

This writes `source/build/qbert.dsk`. The converted graphics and sounds are already in `source/build`. [`source/README.txt`](source/README.txt) says what each file does.

## Rights

This is an unofficial version, not connected with the owners of Q\*bert. The original arcade game is © 1982 D. Gottlieb & Co. Its characters, graphics, sounds and speech belong to their owners. The arcade ROMs are not included.
