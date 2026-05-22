#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   if line:
      strings = line.split()
      first_string = strings[0].lower()
      second_string = strings[1].lower()
      for char in first_string:
         if char in second_string:
            second_string = second_string.replace(char, "", 1)
         else:
            print("False")
            break
      else:
         print("True")
