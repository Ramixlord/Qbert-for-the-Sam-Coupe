Q*BERT for the SAM Coupe - source

auto.z80s   the whole game (Z80, pyz80 syntax)
intro.z80s  plays the Lightning Studios intro, then loads the loading screen
loader.z80s shows the loading screen, loads the game, flashes PRESS ANY KEY
mkdisk.py   puts the DOS, the intro, the loading screen and the game on the disk image
demo.inc    the moves of the demonstration game
assets.py   turns the arcade ROM and speech clips into build/*
data/       sound pitch tracks, the LEVEL screen and the coin sound, captured from
            the original; loading.bin is the loading screen with its palette;
            intro.bin is the Lightning Studios intro from the Moon Cresta disk
build/      converted data, SAMDOS 2, and where qbert.dsk is written
build.sh    ./build.sh                      assemble only
            ./build.sh ROMDIR SAMPLEDIR     reconvert the graphics and speech too

Needs pyz80 (https://github.com/simonowen/pyz80); assets.py also needs
Python 3 with numpy and Pillow.  ROMDIR holds qb-fg0-3.bin, qb-bg0-1.bin
and qb-rom0-2.bin,
SAMPLEDIR holds the fx_*.wav files.

The rounds, enemy lists, intervals, hop speeds and cube rules are read from
the arcade program ROM by assets.py and end up in build/rounds.bin and
build/gen.inc.  In auto.z80s, rests and QREST set the pause between hops.

demo.inc holds the moves of the demonstration game.  They only fit the
present timing, so changing speeds or enemies means recording new ones.

The arcade ROMs are not here.  build/ already holds the converted data, so
./build.sh works without them.

The graphics, sounds and speech come from the 1982 Gottlieb arcade game and remain
the property of their owners.
