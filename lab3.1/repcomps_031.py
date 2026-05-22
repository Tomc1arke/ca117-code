#!/usr/bin/env python3

import sys

def helper(n):
   if n % 3 == 0:
      return n
   else:
      return 0

values = [int(n) for n in sys.stdin.readlines()]

for N in values:
   numbers = list(range(1, N + 1))

   replaced_numbers = [helper(n) for n in numbers]

   print("Non-multiples of 3 replaced:", replaced_numbers)
