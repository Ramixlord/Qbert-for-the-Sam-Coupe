snd_quick: equ snddata+350
fx_hop: equ snddata+0
fx_land: equ snddata+72
fx_up: equ snddata+122
fx_snake: equ snddata+210
fx_side: equ snddata+326
fx_hit: equ snddata+350
fx_fall: equ snddata+352
fx_snkfall: equ snddata+590
fx_prize: equ snddata+776
fx_ride: equ snddata+906
fx_arrive: equ snddata+1300
fx_life: equ snddata+1334
tn_start0: equ snddata+1372
tn_start1: equ snddata+1582
tn_start2: equ snddata+1792
tn_over0: equ snddata+2002
tn_over1: equ snddata+2306
tn_over2: equ snddata+2610
tn_win0: equ snddata+2914
tn_level0: equ UPTUNES+0
tn_level1: equ UPTUNES+228
tn_level2: equ UPTUNES+456
tn_third0: equ UPTUNES+684
tn_third1: equ UPTUNES+912
tn_third2: equ UPTUNES+1140
bontab: defw QUICKUP+0,QUICKUP+74,QUICKUP+128,QUICKUP+190,QUICKUP+260,QUICKUP+332,QUICKUP+394
fx_greenend: equ GRNUP+130
artpage: equ 7
numswear: equ 8
COINCLIP: equ 12
KNOCK: equ 11
numrounds: equ 44
numrows: equ 19
NPAL: equ 6
NSHIFT: equ 62
art_logo: equ 32768
art_lev: equ 36770
art_dig1: equ 41672
art_dig2: equ 41802
art_dig3: equ 41932
art_dig4: equ 42062
art_dig5: equ 42192
art_dig6: equ 42322
art_dig7: equ 42452
art_dig8: equ 42582
art_dig9: equ 42712
fixpal: defb 0,0,0,0,0,0,0,42,38,46,4,64,33,51,62,127
titleblue: equ 9
seq0: defb 4,130,130,255
seq1: defb 132,2,2,130,255
seq2: defb 8,9,4,8,9,4,8,9,132,8,9,3,255
seq3: defb 130,2,2,132,130,2,130,131,130,132,130,2,6,130,2,2,255
seq4: defb 8,9,4,8,9,132,8,9,134,8,9,132,131,8,9,4,7,255
seq5: defb 9,131,8,134,132,8,8,134,8,9,4,9,8,7,9,8,8,132,8,9,255
seq6: defb 130,130,130,132,130,132,130,130,130,131,2,2,2,132,6,130,130,130,130,130,135,255
seq7: defb 130,7,132,9,8,9,130,4,2,8,134,2,132,8,6,9,130,132,8,9,9,130,131,2,4,9,132,8,130,135,132,9,255
seq8: defb 4,2,2,2,2,2,6,2,2,2,2,3,2,2,2,2,2,8,134,2,2,9,2,2,255
seq9: defb 132,2,2,132,135,130,2,130,132,130,131,134,255
seq10: defb 132,134,130,2,4,135,130,131,8,9,4,8,9,4,8,9,132,8,9,3,255
seqtab: defw seq0,seq1,seq2,seq3,seq4,seq5,seq6,seq7,seq8,seq9,seq10
hop0: defb 17,1,2,3,4,5,6,7,8,8,9,10,11,12,13,14,15,16,251,246,242,238,235,232,230,228,226,225,225,225,225,226,228,230,232,254,252,250,249,249,249,249,250,252,254,0,3,6,10,14,19,24
hop1: defb 12,1,3,4,5,7,8,9,11,12,13,15,16,249,244,239,234,231,229,227,226,227,228,229,232,253,252,251,250,251,253,255,2,7,12,17,24
hop2: defb 10,2,3,5,6,8,10,11,13,14,16,248,242,237,233,230,228,227,228,229,232,253,252,251,252,254,1,5,10,16,24
hop3: defb 9,2,4,5,7,9,11,12,14,16,248,242,237,233,230,229,229,230,232,254,253,253,254,1,5,10,16,24
hop4: defb 8,2,4,6,8,10,12,14,16,248,241,235,232,229,229,230,232,254,253,253,0,3,9,16,24
hop5: defb 6,3,5,8,11,13,16,246,238,232,230,230,232,254,254,0,6,14,24
hop6: defb 15,254,252,251,250,250,250,251,252,253,255,2,5,8,12,16,0,0,255,255,254,253,251,250,248,246,243,241,238,235,232,255,254,254,255,255,1,2,4,7,10,13,17,22,27,32,2,3,4,5,6,6,6,6,6,6,5,4,3,2,0
hoptabs: defw hop0,hop1,hop2,hop3,hop4,hop5
hopside: equ hop6
rules: defb 2,1,2,0,1,0
 defb 2,2,2,1,1,1
 defb 1,2,2,0,0,1
 defb 1,2,2,0,0,0
 defb 2,1,0,2,1,0
 defb 2,1,0,0,1,0
 defb 1,2,1,0,0,1
 defb 1,2,1,0,0,0
 defb 1,2,0,1,1,1
 defb 1,2,0,1,2,0
smptab:
 defb 4
 defw 32768,5859
 defb 4
 defw 38627,1723
 defb 4
 defw 40350,1166
 defb 4
 defw 41516,3036
 defb 4
 defw 44552,3179
 defb 4
 defw 47731,4224
 defb 5
 defw 35571,2413
 defb 5
 defw 37984,2893
 defb 5
 defw 40877,3257
 defb 5
 defw 44134,4032
 defb 5
 defw 48166,3047
 defb 6
 defw 34829,559
 defb 6
 defw 35388,3659
