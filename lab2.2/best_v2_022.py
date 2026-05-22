#!/usr/bin/env python3

import sys

def find_best_student(filename):
      with open(filename, "r") as f:
         best_student = ""
         best_mark = -1

         for line in f:
            mark, student = line.strip().split(" ", 1)
            try:
               mark = int(mark)
            except ValueError:
               print("Invalid mark", mark, "encountered. Exiting.")
               return

            if mark > best_mark:
               best_mark = mark
               best_student = student

         print("Best student:", best_student)
         print("Best mark:", best_mark)

if len(sys.argv) != 2:
   print("Usage python3 best_v2_022.py <filename>")
else:
   filename = sys.argv[1]
   find_best_student(filename)
