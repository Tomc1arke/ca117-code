#!/usr/bin/env python3

def if_its_magic(n):
   while n > 0:
      if n % 10 != 3 and n % 10 != 9:
         return False
      n = n // 10
   return True

def magic_number(m):
   count = 0
   n = 1
   while count < m:
      if if_its_magic(n):
         count += 1
      n += 1
   return n - 1

m = int(input())
print(magic_number(m))
