#!/usr/bin/env python3

import sys

for line in sys.stdin:
   numbers = [int(n) for n in line.strip().split()]
   # print(numbers)

   uniques = [n for n in numbers if numbers.count(n) == 1]
   # print(uniques)

   print(max(uniques)) 
   #default="none"))
