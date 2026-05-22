#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip()
   chopped = line[1:len(line)-1]
   capital1 = str.upper(line[0])
   capital2 = str.upper(line[-1])
   print(capital1 + chopped + capital2)
   i = i + 1
