#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   if line:
      strings = line.split()
      first_string = strings[0].lower()
      second_string = strings[1].lower()
      if first_string in second_string:
         print("True")
      else:
         print("False")
