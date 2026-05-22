#!/usr/bin/env python3

def minimum(lst):
   if len(lst) == 1:
      return lst[0]
   else:
      rest_min = minimum(lst[1:])
      return lst[0] if lst[0] < rest_min else rest_min
