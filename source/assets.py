#!/usr/bin/env python3
"""Turn the arcade ROM graphics, the speech clips and the measured sound
tracks into the binary data that auto.z80s includes.

usage: assets.py ROMDIR SAMPLEDIR OUTDIR"""
import sys, os, json, math, wave
import numpy as np
from PIL import Image

ROM, WAVS, OUT = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
def out(name, data):
    data = bytes(data); open(os.path.join(OUT, name), 'wb').write(data); return len(data)

# ---------------------------------------------------------------- sprites
pl = [np.unpackbits(np.frombuffer(open(f'{ROM}/qb-fg{i}.bin','rb').read(), np.uint8)).reshape(256,16,16) for i in range(4)]
raw = pl[3]*8 + pl[2]*4 + pl[1]*2 + pl[0]
spr = lambda n: np.rot90(raw[n], 1)

IDS = (list(range(204,212))            # 0  player: UR UL DR DL, each rest/air
     + [189,191,193,195]               # 8  snake head (only when airborne)
     + list(range(196,204))            # 12 snake body
     + [212,213, 214,215, 216,217]     # 20 purple, 22 red, 24 green ball
     + list(range(218,226))            # 26 Ugg: up-left x4, sideways x4
     + [230,231,232,233,226,227,228,229] # 34 Wrongway: up-right x4, sideways x4
     + list(range(234,242))            # 42 Slick: DL x4, DR x4
     + list(range(242,250))            # 50 Sam
     + [250,251,252,253]               # 58 disc
     + [138,137,136,135,134,133])      # 62 speech bubble
NSHIFT = 62
def pack(a):
    a = a.astype(np.uint8); return ((a[:, 0::2] << 4) | a[:, 1::2]).tobytes()
even = b''.join(pack(spr(n)) for n in IDS)
odd = b''
for n in IDS[:NSHIFT]:
    b = np.zeros((16,18), np.uint8); b[:,1:17] = spr(n); odd += pack(b)
out('spr_even.bin', even); out('spr_odd.bin', odd)
out('masktab.bin', [((0xF0 if not b & 0xF0 else 0) | (0x0F if not b & 15 else 0)) for b in range(256)])

# ---------------------------------------------------------------- font
bg = np.frombuffer(open(f'{ROM}/qb-bg0.bin','rb').read() + open(f'{ROM}/qb-bg1.bin','rb').read(), np.uint8)
bg = np.stack([bg >> 4, bg & 15], 1).reshape(256,8,8)
def glyph(n):
    t = np.rot90(bg[n], 1); return [int(''.join('1' if v else '0' for v in r), 2) for r in t]
hand = {' ':[0]*8, '+':[0,16,16,124,16,16,0,0], ';':[0,0,24,24,0,24,24,16], ':':[0,0,24,24,0,24,24,0], '*':[0,16,84,56,124,56,84,16], '/':[2,4,4,8,16,32,64,0], "'":[24,24,16,0,0,0,0,0], ',':[0,0,0,0,0,24,24,16],
        '<':[0,8,24,56,120,56,24,8], '>':[0,32,48,56,60,56,48,32]}
rom = {'.':37, '!':179, '?':180, '\x5e':181, '-':194, '=':233}
rom.update({str(i): i for i in range(10)}); rom.update({chr(65+i): 10+i for i in range(26)})
font = []
for c in range(32, 96):
    ch = chr(c); font += glyph(rom[ch]) if ch in rom else hand.get(ch, [0]*8)
out('font.bin', font)

# ---------------------------------------------------------------- big art
def art(a):
    return bytes([a.shape[1]//2, a.shape[0]]) + pack(a)
logo = np.zeros((40, 200), np.uint8); x = 0
for n in (187, 186, 185, 184, 183, 182):
    g = np.kron(spr(n), np.ones((2,2), np.uint8)); logo[4:36, x:x+32] = np.where(g, g, logo[4:36, x:x+32]); x += 32
sh = np.zeros_like(logo); sh[2:, 2:] = logo[:-2, :-2]
logo = np.where(logo, logo, np.where(sh, 7, 0)).astype(np.uint8)       # red drop shadow
im = np.array(Image.open(f'{HERE}/data/level_screen.png').convert('RGB'))[143:193, 22:218]
want = {(0x55,0x44,0xee):4, (0x55,0xaa,0x99):1, (0x33,0x44,0x44):3}
lev = np.zeros(im.shape[:2], np.uint8)
for (r,g,b), v in want.items(): lev[(abs(im.astype(int) - (r,g,b)).sum(2) < 48)] = v
bigdig = [spr(n) for n in (177,176,175,174,173,172,171,170,169)]
arts = [art(logo), art(lev)] + [art(d) for d in bigdig]
ring = np.array(Image.open(f'{HERE}/data/level_screen.png').convert('RGB'))[200:232, 104:136].astype(int)
ring = np.where((ring[:,:,1] > 80) & (ring[:,:,0] < 60) & (ring[:,:,2] < 60), 11, 0).astype(np.uint8)
out('ring.bin', art(ring))
base = 0; offs = []; blob = b''
for a in arts: offs.append(0x8000 + len(blob)); blob += a
out('art.bin', blob)

# ---------------------------------------------------------------- palettes
BY_EYE = {0x630: 36, 0x06e: 29, 0x28c: 81}      # nearer to the arcade than the sum below finds
def sam(rgb):
    """0xRGB (4 bits each) -> nearest SAM palette value"""
    if rgb in BY_EYE: return BY_EYE[rgb]
    best = None
    t = [(rgb >> s & 15) / 15 for s in (8,4,0)]
    for v in range(128):
        lo = v >> 3 & 1
        r = ((v >> 5 & 1)*4 + (v >> 1 & 1)*2 + lo)/7
        g = ((v >> 6 & 1)*4 + (v >> 2 & 1)*2 + lo)/7
        b = ((v >> 4 & 1)*4 + (v & 1)*2 + lo)/7
        d = 3*(r-t[0])**2 + 4*(g-t[1])**2 + 2*(b-t[2])**2
        if best is None or d < best[0]: best = (d, v)
    return best[1]
A='5a9 dd0 344 54e f66'; B='630 ed7 f72 2b3 04d'; C='777 444 222 26c bcc'; D='788 06e 119 906 ab1'; E='000 cc0 000 f66 04e'; F='bb2 039 b33 28c 807'
# palette, top colour at start, target colour (palette entries), as measured per round
rounds = [(A,4,2),(B,2,5),(C,5,2),(D,2,5), (B,5,4),(D,4,5),(A,5,2),(E,2,4), (F,4,2),(C,2,5),(B,5,2),(A,2,4),
          (B,4,5),(E,5,2),(A,2,4),(D,4,5), (A,5,4),(B,4,2),(C,2,5),(D,5,4), (B,4,2),(D,2,5),(A,5,4),(E,4,2),
          (F,2,5),(C,5,4),(B,4,2),(A,2,5), (B,5,4),(E,4,2),(A,2,5),(D,5,4),
          # level 9, which goes round these for ever
          (A,4,2),(B,2,5),(F,5,4),(D,4,2), (A,2,5),(B,5,4),(F,4,2),(D,2,5), (A,5,4),(B,4,2),(F,2,5),(D,5,4)]
PALS = [A, B, C, D, E, F]; NROWS = 19
# everything else about a round comes from the program ROM itself
prog = b''.join(open(f'{ROM}/qb-rom{i}.bin','rb').read() for i in (2,1,0))       # at A000
B = lambda a: prog[a-0xA000]
W = lambda a: B(a) | B(a+1) << 8
TICK = 13/32                       # our 25Hz ticks per arcade frame
SPEEDS = [0xAC54, 0xAC6C, 0xAC84, 0xAC9C, 0xACB4, 0xACCC]                 # slow to fast
seqs = []; cols = []; t = bytearray()
def foe(w):
    """arcade spawn code -> our type, +128 for the round's faster speed"""
    al, ah = w & 255, w >> 8
    if al & 6 >= 4: return 8 if al & 6 == 4 else 9                        # Ugg, Wrongway
    k = {0x00: 3, 0x20: 2, 0x60: 4, 0x40: 6 if ah == 0x08 else 7}[al & 0xE0]
    return k | (0x80 if al & 2 else 0)
for i, (p, s, g) in enumerate(rounds):
    r = W(0xA899 + 2*min(i, 18))
    mid = 11 - s - g
    if i < 18: assert [s, mid, g] == [(4,2,5)[B(r+k)] for k in range(3)], i
    q = W(r+13); sq = []
    while W(q) != 0xFFFF: sq.append(foe(W(q))); q += 2
    if sq not in seqs: seqs.append(sq)
    cols.append(PALS.index(p) << 4 | s-2 << 2 | g-2)
    if i >= NROWS: continue
    t += bytes([B(r+6) & 127, B(r+7) & 127,                               # 0: discs
                SPEEDS.index(W(r+0x11)) << 4 | SPEEDS.index(W(r+0x13)),    # 2: slow, fast speeds
                seqs.index(sq), B(r+3), B(r+4) | B(r+5) << 4,              # 3: list, interval, greens
                round(W(r+9)*TICK), B(r+8)//12])                           # 6: freeze time, cube rule
out('rounds.bin', bytes(sam(int(c,16)) for p in PALS for c in p.split()) + bytes(cols) + t)
# cube rules: next state for the player, then what Slick and Sam leave (0 start 1 half way 2 target)
st = {0xD1C: 0, 0xD1D: 1, 0xD1E: 2}
rules = [[st.get(W(0xA821 + 12*k + 2*i), i % 3) for i in range(6)] for k in range(10)]
# hops: ticks, then x, y going up, y going down after each tick; the arc is the ROM's gravity
def signed(a): v = W(a); return v - 65536 if v & 32768 else v
def arc(n, dist, h): return [round(dist*k/n - h*k/n*(1-k/n)) & 255 for k in range(1, n+1)]
hops = []
for a in SPEEDS:
    g, land, v0 = -signed(a+4), signed(a), signed(a+12)
    fr = (land + v0)/g; n = int(fr*TICK + .5); h = g*fr*fr/512
    hops.append([n] + [round(16*k/n) for k in range(1, n+1)] + arc(n, -24, h) + arc(n, 24, h))
side = 0xACE4; fr = (signed(side) - signed(side+12))/signed(side+4); n = round(fr*TICK)
hx, hy = signed(side+6)*fr*fr/512, signed(side+4)*fr*fr/512
# Ugg and Wrongway: up (x, y) then sideways (x, y); their gravity pulls into the wall
hops.append([n] + arc(n, 16, hx) + arc(n, -24, -hy) + arc(n, 32, hx) + arc(n, 0, -hy))
print('hop ticks', [h[0] for h in hops], 'lists', [len(s) for s in seqs])
fixed = '000 000 000 000 000 000 000 e12 e50 f70 060 080 706 b0b e69 fff'.split()
fixpal = [sam(int(c,16)) for c in fixed]

# ---------------------------------------------------------------- sound
def reg(f, v):
    """frequency, volume 0-15 -> two bytes: SAA frequency, octave<<4 | volume"""
    if f <= 0 or v <= 0: return bytes([0, 0])
    for o in range(8):
        n = 511 - 15625 * 2**o / f
        if 0 <= round(n) <= 255: return bytes([round(n), o << 4 | v])
    return bytes([0, v]) if f < 31 else bytes([255, 0x70 | v])
END = b'\0\x80'
def line(pts, vol=12):
    return b''.join(reg(f, vol if not isinstance(vol, list) else vol[i]) for i, f in enumerate(pts)) + END
def slide(a, b, n, vol=12):
    return b''.join(reg(a + (b-a)*i/(n-1), vol) for i in range(n))
T = {int(k): v for k, v in json.load(open(f'{HERE}/data/fx_tracks.json')).items()}
fx = {}
# the quick sweeps, 300 steps a second, measured from the arcade sound board
Q = json.load(open(f'{HERE}/data/hops.json'))
for k, c, v in (('hop',11,13), ('land',10,9), ('up',24,9), ('snake',12,9), ('side',9,9)):
    fx[k] = line(Q[str(c)], v)
quick = sum(map(len, fx.values()))
fx['hit']    = END                                      # only silence: being caught is a noise now
fx['fall']   = slide(196,262,14,13) + slide(262,60,104,13) + END
fx['snkfall']= slide(780,100,92,13) + END
fx['prize']  = b''.join(reg(x[0][0], 12) if x else b'\0\0' for x in T[25][:64]) + END
# the disc: rising sweeps, each starting higher, until he lets go; then a falling one
RG = json.load(open(f'{HERE}/data/ride_green.json'))
fx['ride']   = line(RG['ride'], 9)
fx['arrive'] = line(RG['drop'], 12)
fx['life']   = line(sum([[f]*3 for f in (523,659,784,1047,784,1047)], []), 13)
def tune(k, n, vol=12):
    """three voices from the recorded notes, snapped to semitones"""
    v = [b'', b'', b'']
    for fr in T[k][:n]:
        m = max((q for _, q in fr), default=1)
        for i in range(3):
            f, q = fr[i] if i < len(fr) else (0, 0)
            if f: f = 440*2**(round(12*math.log2(f/440))/12); q = max(4, round(vol*(q/m)**.7))
            v[i] += reg(f, q)
    return [x + END for x in v]
CUT = 113                                              # his first hop cuts the longer level tunes here
snd = b''; inc = [f'snd_quick: equ snddata+{quick}']
for k, d in fx.items(): inc.append(f'fx_{k}: equ snddata+{len(snd)}'); snd += d
tunes = {'start': tune(38,200), 'over': tune(41,200),
         'win': [b''.join(reg(x[0][0], 13) if x else b'\0\0' for x in T[34]) + END]}
for k, vs in tunes.items():
    for i, d in enumerate(vs): inc.append(f'tn_{k}{i}: equ snddata+{len(snd)}'); snd += d
# no room below for these: they go in the upper block
up = b''
for k, vs in {'level': tune(39,CUT), 'third': tune(40,CUT)}.items():
    for i, d in enumerate(vs): inc.append(f'tn_{k}{i}: equ UPTUNES+{len(up)}'); up += d
out('tunes.bin', up); assert len(up) <= 0xfc00 - 0xf6a0
bon = b''; tab = []
for k in range(1, 8): tab.append(f'QUICKUP+{len(bon)}'); bon += line(Q[str(k)], 13)
out('bonus.bin', bon); inc.append('bontab: defw ' + ','.join(tab))
# the green ball: eight notes over and over, faster and faster, then a run down
# to say that time is nearly up.  Each note starts plain and turns shrill
gr = b''
for n in RG['green']:
    for f, v in zip([n[0]]*4 + [n[1]]*2 + [n[2]]*2, (12,11,10,9,6,5,3,1)): gr += reg(f, v)
gr += b'\0\x81'                                       # round again
inc.append(f'fx_greenend: equ GRNUP+{len(gr)}')
for f in RG['greenend']:
    for m, v in ((1,12), (1,10), (3,6), (5,3)): gr += reg(f*m, v)
gr += END
out('green.bin', gr); assert len(bon) <= 0x200 and len(gr) <= 0x200
print('low sound', len(snd), 'upper tunes', len(up), 'bonus', len(bon))
out('snd.bin', snd)

# ---------------------------------------------------------------- speech, 3+3 bit PCM for two SAA channels
RATE = 8000
def knock():
    """the cabinet's knocker heard as a knock on the head: nearly all of the clip is a rumble
    below 100 Hz that small speakers lose, so turn that down and keep the crack and the body"""
    w = wave.open(f'{WAVS}/knocker.wav'); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)
    sr = w.getframerate(); f = np.fft.rfftfreq(8192, 1/sr); F = np.fft.rfft(a, 8192)
    a = np.fft.irfft(F / (1 + (130/np.maximum(f, 1))**4), 8192)
    i = int(np.argmax(abs(a) > .12*abs(a).max())); n = int(.14*sr); a = a[max(0, i-8):][:n]
    a = np.interp(np.arange(int(len(a)*RATE/sr))*sr/RATE, np.arange(len(a)), a)
    a = np.tanh(1.8*a/abs(a).max())/np.tanh(1.8)              # louder, without hard clipping
    a[-240:] *= np.linspace(1, 0, 240)
    q = np.clip(np.round((a + 1)*7), 0, 14).astype(np.uint8); q = q[:len(q) & ~1]
    return (q[0::2] << 4 | q[1::2]).tobytes()
def pcm(name):
    if name == 'knock': return knock()
    d = f'{HERE}/data' if name == 'coin' else WAVS          # the coin came from the sound ROM
    w = wave.open(f'{d}/{name}.wav'); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)
    n = int(len(a) * RATE / w.getframerate()); F = np.fft.rfft(a)
    k = n//2 + 1; G = np.zeros(k, complex); m = min(k, len(F)); G[:m] = F[:m]
    a = np.fft.irfft(G, n); a /= np.percentile(abs(a), 99.5)
    a = np.clip(a * 1.15, -1, 1); q = np.zeros(n, np.uint8)
    for i, s in enumerate(a):                          # 15 levels, centred on 7
        t = (s + 1) * 7; v = min(14, max(0, round(t))); q[i] = v
    f = min(60, n//4); ramp = np.arange(f)/f           # fade from/to silence level 0
    q[:f] = q[:f]*ramp; q[-f:] = q[-f:]*ramp[::-1]
    if len(q) & 1: q = q[:-1]
    b = (q[0::2] << 4 | q[1::2]).astype(np.uint8).tobytes(); return b
sw = [f'fx_18{c}' for c in 'abcdefgh']      # sound 18 is his voice; the other groups are other characters
names = ['fx_28', 'fx_36', 'knocker'] + sw + ['knock', 'coin']
blob = b''; tab = []
for n in names:
    d = pcm(n); tab.append((4 + len(blob)//16384, 0x8000 + len(blob) % 16384, len(d))); blob += d
print('speech', len(names), 'clips', len(blob), 'bytes')
ap = 4 + (len(blob) + 16383)//16384
assert 0x8000 < len(blob) <= 0xa000                    # auto.z80s keeps some code after it
out('samples.bin', blob)

with open(f'{OUT}/gen.inc', 'w') as f:
    f.write('\n'.join(inc) + '\n')
    f.write(f'artpage: equ {ap}\nnumswear: equ {len(sw)}\nCOINCLIP: equ {len(names)-1}\nKNOCK: equ {len(names)-2}\nnumrounds: equ {len(rounds)}\nnumrows: equ {NROWS}\nNPAL: equ {len(PALS)}\nNSHIFT: equ {NSHIFT}\n')
    for n, o in zip(['logo','lev'] + [f'dig{i}' for i in range(1,10)], offs): f.write(f'art_{n}: equ {o}\n')
    f.write('fixpal: defb ' + ','.join(map(str, fixpal)) + '\n')
    f.write(f'titleblue: equ {sam(0x327)}\n')
    db = lambda v: ' defb ' + ','.join(map(str, v)) + '\n'
    for k, s in enumerate(seqs): f.write(f'seq{k}:' + db(s + [255]))
    f.write('seqtab: defw ' + ','.join(f'seq{k}' for k in range(len(seqs))) + '\n')
    for k, h in enumerate(hops): f.write(f'hop{k}:' + db(h))
    f.write('hoptabs: defw ' + ','.join(f'hop{k}' for k in range(6)) + '\nhopside: equ hop6\n')
    f.write('rules:' + ''.join(db(r) for r in rules))
    f.write('smptab:\n' + ''.join(f' defb {p}\n defw {o},{l}\n' for p, o, l in tab))
print('snd', len(snd), 'art', len(arts), 'art page', ap, 'artlen', sum(map(len, arts)), 'spr', len(even)+len(odd))
