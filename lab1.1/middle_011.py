#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   if line:
      length = len(line)
      if length % 2 == 0:
         print("No middle character!")
      else:
         middle_index = length // 2
         middle_character = line[middle_index]
         print(middle_character)
