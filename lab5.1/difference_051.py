#!/usr/bin/env python3

import sys

line1 = sys.stdin.readline().strip()
line2 = sys.stdin.readline().strip()

output = ""
i = 0
while i < len(line1):
   if line1[i] == line2[i]:
      output += "-"
   else:
      output += "*"
   i = i + 1

print(line1)
print(line2)
print(output)
