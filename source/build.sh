#!/bin/sh
# build.sh ROMDIR SAMPLEDIR   (needs python3 with numpy+Pillow, and pyz80)
set -e
cd "$(dirname "$0")"
[ -n "$2" ] && python3 assets.py "$1" "$2" build
pyz80 --intdiv --nozip --obj=build/game.obj -o build/game.dsk --exportfile=build/symbols auto.z80s
pyz80 --intdiv --nozip --obj=build/intro.obj -o build/intro.dsk intro.z80s
pyz80 --intdiv --nozip --obj=build/loader.obj -o build/loader.dsk loader.z80s
python3 mkdisk.py build/samdos2 build/intro.obj data/intro.bin data/loading.bin build/loader.obj build/font.bin build/game.obj build/qbert.dsk
