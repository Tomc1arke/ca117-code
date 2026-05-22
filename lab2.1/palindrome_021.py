#!/usr/bin/env python3

import sys

def palindrome(s):
   p = []
   for c in s:
      if c.isalnum():
         p.append(s)
   return p == p[::-1]

def main():
   for line in sys.stdin:
      print(palindrome(line.strip().lower()))

if __name__ == "__main__":
   main() 
