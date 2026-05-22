#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip()
   if line[-1] == "h" and line[-2] == "c":
      print(line + "es")
      i = i + 1
   elif line[-1] == "h" and line[-2] == "s":
      print(line + "es")
      i = i + 1
   elif line[-1] == "x":
      print(line + "es")
      i = i + 1
   elif line[-1] == "s":
      print(line + "es")
      i = i + 1
   elif line[-1] == "z":
      print(line + "es")
      i = i + 1
   else:
      print(line)
      i = i + 1
