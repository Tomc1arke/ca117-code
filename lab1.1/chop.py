#!/usr/bin/env

import sys

lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip()
   #print(line)
   chopped = line[1:len(line)-1]
   if len(chopped) > 0:
      print(chopped)
   i = i + 1

