#!/usr/bin/env python3

import sys

def anagram(left, right):
   for c in left:
      if c not in right:
         return False
      right = right.replace(c, "", 1)
   return not right

def main():
   for line in sys.stdin:
      [left, right] = line.strip().split()
      print(anagram(left, right))

if __name__ == "__main__":
   main()

