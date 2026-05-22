#!/usr/bin/env python3

import sys
import math

for line in sys.stdin:
   precision = int(line.strip())
   pi = f"{math.pi:.{precision}f}"
   print(pi)
