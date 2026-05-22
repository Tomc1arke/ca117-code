#!/usr/bin/env python3

import sys
lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip().split()
   x = line[0]
   x = int(x)
   y = line[1]
   y = int(y)
   if x < 0 and y > 0:
      print(4)
   elif x < 0 and y < 0:
      print(3)
   elif x > 0 and y < 0:
      print(2)
   elif x > 0 and y > 0:
      print(1)
   i = i + 1
