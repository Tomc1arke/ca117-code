#!/ysr/bin/env python3

import sys
lines = sys.stdin.readlines()

i = 0
while i < len(lines):
   line = lines[i]
   line = line.strip()
   choc = 400
   cal_d = int(line)
   if cal_d == 0:
      print(0)
   elif cal_d <= 400:
      print(1)
   elif cal_d % 400 == 0:
      print(cal_d // choc)
   else:
      print((cal_d // choc) + 1)
   i = i + 1
