#!/usr/bin/env python3

import sys

def convert(d, t):
   try:
      return d[int(t)]
   except (ValueError, KeyError):
      return "unknown"

d = {0: "zero",
     1: "one",
     2: "three",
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
   num_list = [convertt(d, t)] for t in tokens]
   print(word_list)

if __name__ == "__main__":
   main()
