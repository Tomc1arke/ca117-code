#!/usr/bin/env python3

import sys
total = 0

for line in sys.stdin:
   line = line.strip()
   lower = 0
   upper = 0
   digit = 0
   symbol = 0
   for c in line:
      if c.islower():
         lower = 1
      elif c.isdigit():
         digit = 1
      elif c.isupper():
         upper = 1
      else:
         symbol = 1

   print(lower + upper + digit + symbol)
