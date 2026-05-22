#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   chopped = line[1:-1]
   if chopped:
      print(chopped)
