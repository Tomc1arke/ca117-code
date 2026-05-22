#!/usr/bin/env python3

import sys

input = sys.stdin.readline().strip()
a, b = input.split()

# here we arrange a loop until we find the shared letter X, then it is terminated
X = None
for i in range(len(a)-1, -1, -1):
   if a[i] in b:
      X = a[i]
      break

crossword_grid = [["." for j in range(len(b))] for i in range(len(a))]
for i in range(len(a)):
   if a[i] == X:
      for j in range(len(b)):
         crossword_grid[i][j] = b[j]
   else:
      crossword_grid[i][b.rfind(X)] = a[i]

for i in range(len(a)):
   for j in range(len(b)):
      sys.stdout.write(crossword_grid[i][j])
   sys.stdout.write("\n")
