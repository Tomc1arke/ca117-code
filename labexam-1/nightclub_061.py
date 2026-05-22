#!/usr/bin/env python3

import sys

capacity = int(input())
total = 0
denied = 0

for line in sys.stdin:
   name, amount = line.strip().split()
   amount = int(amount)

   if name == "enter":
      if total + amount <= capacity:
         total = total + amount
      else:
         denied = denied + 1
   elif name == "leave":
      total = total - amount

print(denied)
