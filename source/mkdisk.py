#!/usr/bin/env python3
"""mkdisk.py SAMDOS LAUNCHER INTRO PICTURE LOADER FONT GAME OUT.dsk
Put the DOS, the intro, the loading screen with its loader, and the game on a disk image."""
import sys

def at(track, side, sector): return (track*2 + side)*5120 + (sector - 1)*512

disk = bytearray(819200); entries = used = 0

def add(name, data, page, offset=0, exe=None):
    global entries, used
    n = (len(data) + 9 + 509)//510
    d = at(entries//20, 0, 1 + entries%20//2) + 256*(entries%2); entries += 1
    place = lambda k: ((4 + k//10)%80 + 128*((4 + k//10)//80), k%10 + 1)
    disk[d] = 19                                            # a code file
    disk[d+1:d+11] = name.ljust(10).encode()
    disk[d+11:d+15] = bytes([n >> 8, n & 255, *place(used)])
    for k in range(used, used + n): disk[d+15 + k//8] |= 1 << (k & 7)
    size = [len(data) >> 14, len(data) & 255, (len(data) & 16383) >> 8]
    disk[d+236:d+242] = bytes([page, offset & 255, 128 + (offset >> 8), *size])
    disk[d+242:d+245] = bytes([exe[0] + 1, exe[1] & 255, 128 + (exe[1] >> 8)]) if exe else b'\xff'*3
    disk[d+245:d+250] = bytes([24, 12, 126, 12, 0])         # a fixed date
    body = bytes([19, size[1], size[2], offset & 255, 128 + (offset >> 8), 0, 0, size[0], page]) + data
    for k in range(n):
        t, s = place(used + k); p = at(t & 127, t >> 7, s)
        nxt = bytes(place(used + k + 1)) if k + 1 < n else b'\0\0'
        disk[p:p+512] = body[510*k:510*k+510].ljust(510, b'\0') + nxt
    used += n

dos, launch, intro, pic, loader, font, game = [open(f, 'rb').read() for f in sys.argv[1:8]]
assert len(launch) <= 256 and len(pic) == 24617 and used + len(game) < 700000

def message(text, x, y, w, h):
    """the picture from (x, y) with the text in it, white with a black edge"""
    row = [[v for b in pic[128*(y+j) + x//2:][:w//2] for v in (b >> 4, b & 15)] for j in range(h)]
    dots = [(1 + 8*k + i, 1 + j) for k, c in enumerate(text) for j in range(8) for i in range(8)
            if font[8*(ord(c) - 32) + j] & 128 >> i]
    dots = [(i + (w - 8*len(text))//2 - 1, j) for i, j in dots]
    for colour, near in (0, (-1, 0, 1)), (15, (0,)):
        for i, j in dots:
            for a in near:
                for b in near:
                    if 0 <= i+a < w and 0 <= j+b < h: row[j+b][i+a] = colour
    return b''.join(bytes(r[i] << 4 | r[i+1] for i in range(0, w, 2)) for r in row)

screen = pic.ljust(0x6100, b'\0') + loader
assert len(screen) <= 0x6400
screen = screen.ljust(0x6400, b'\0') + message('PRESS ANY KEY', 66, 182, 108, 10)   # as in loader.z80s

add('samdos2', dos, 1)
add('AUTOqbert', launch.ljust(256, b'\0') + intro, 9, 0x3f00, exe=(9, 0x3f00))
add('picture', screen, 8)
add('qbert', game, 2, exe=(2, 0))
open(sys.argv[8], 'wb').write(disk)
