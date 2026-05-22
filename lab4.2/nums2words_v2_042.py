#!/usr/bin/env python3

import sys

def convert(d, t):
   try:
      return d[int(t)]
   except (ValueError, KeyError):
      return "unknown"

def main():

   d = {0: "zero",
        1: "one",
        2: "two",
        3: "three",
        4: "four",
        5: "five",
        6: "six",
        7: "seven",
        8: "eight",
        9: "nine",
        10: "ten"}

   for line in sys.stdin:
      tokens = line.strip().split()
      num_list = [convert(d, t) for t in tokens]
      word_list = " ".join(num_list)
      print(word_list)

if __name__ == "__main__":
   main()
