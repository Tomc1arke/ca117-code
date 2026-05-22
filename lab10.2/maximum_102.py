#!/usr/bin/env python3

def maximum(lst):
   if len(lst) == 1:
      return lst[0]
   else:
      rest_max = maximum(lst[1:])
      return lst[0] if lst[0] > rest_max else rest_max
