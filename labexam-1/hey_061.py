#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip()
   middle = line[1:-1]
   middle_mul = middle * 2
   print(line[0] + middle_mul + line[-1])
   i = i + 1
