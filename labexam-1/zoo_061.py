#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip().split()
   print(line)
   i = i + 1
