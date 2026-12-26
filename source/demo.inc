; the demonstration game: ticks to wait*8 + direction (0 UR 1 UL 2 DR 3 DL,
; 5 stay put), 255 = the end.  It only fits this seed and these rules.
DEMOSEED: equ 34775
demomoves: defb 10,9,11,11,11,11,11,10,8,11,9,11,8,8,10,10,8,8,9,8
        defb 10,8,10,10,8,11,11,11,10,10,10,8,10,8,9,10,253,253,253,253,255
