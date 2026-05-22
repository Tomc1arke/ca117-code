#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()

for line in lines:
   list = line.strip().split()
   A = int(list[0])
   B = int(list[1])
   C = int(list[2])
   if A + B == C or B + A == C:
      print("yes")
   elif A - B == C or B - A == C:
      print("yes")
   elif A * B == C or B * A == C:
      print("yes")
   elif A / B == C or B / A == C:
      print("yes")
   else:
      print("no")
