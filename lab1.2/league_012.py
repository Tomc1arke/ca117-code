#!/usr/bin/env python3

import sys
lines = sys.stdin.readlines()

print("POS CLUB                     P   W   D   L  GF  GA  GD PTS")

for line in lines:
   values = line.strip().split()
   pos = values[0]
   club = " ".join(values[1:-8])
   p, w, d, l, gf, ga, gd, pts = values[-8:]

   formatted_line = f"{pos:>3} {club:<23} {p:<1} {w:>3} {d:>3} {l:>3} {gf:>3} {ga:>3} {gd:>3} {pts:>3}"
   print(formatted_line)
