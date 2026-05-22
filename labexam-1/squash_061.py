#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   squashed = []
   count = 1

   for i in range(1, len(line)):
      if line[i] == line[i - 1]:
         count += 1
      else:
         squashed.append(str(count) + line[i - 1])
         count = 1

   squashed.append(str(count) + line[-1]
   squashed_line = ''.join(squashed)
   print(squashed_line)
