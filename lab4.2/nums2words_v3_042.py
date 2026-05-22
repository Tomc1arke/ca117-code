#!/usr/bin/env python3

import sys

m = {}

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

with open(sys.argv[1], "r") as f:
   for line in f:
      [source, dest] = line.strip().split()
      m[source] = dest

   for line in sys.stdin:
      tokens = line.strip().split()
      num_list = [m[d[int(t)]] for t in tokens]
      word_list = " ".join(num_list)
      print(word_list)
