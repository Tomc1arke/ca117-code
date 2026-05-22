#!/usr/bin/env python3

import sys

for line in sys.stdin:
   prices = list(map(int, line.strip().split()))
   prices.sort()
   total_cost = sum(prices[2:])
   print(total_cost)
