#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip()
   replaced = ""
   for char in line:
      if char == '<':
         if replaced:
            replaced = replaced[:-1]
      else:
         replaced = replaced + char
   print(replaced)
   i = i + 1
