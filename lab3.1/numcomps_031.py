#!/usr/bin/env python3

import sys

values = [int(n) for n in sys.stdin.readlines()]

for N in values:
   numbers = list(range(1, N + 1))

   multiples_of_3 = [num for num in numbers if num % 3 == 0]
   squares_of_3 = [num ** 2 for num in multiples_of_3]
   multiples_of_4 = [num for num in numbers if num % 4 == 0]
   double_4 = [num * 2 for num in multiples_of_4]
   mul_3_or_4 = [num for num in numbers if num % 3 == 0 or num % 4 == 0]
   mul_3_and_4 = [num for num in numbers if num % 3 == 0 and num % 4 == 0]

   print("Multiples of 3:", multiples_of_3)
   print("Multiples of 3 squared:", squares_of_3)
   print("Multiples of 4 doubled:", double_4)
   print("Multiples of 3 or 4:", mul_3_or_4)
   print("Multiples of 3 and 4:", mul_3_and_4)
