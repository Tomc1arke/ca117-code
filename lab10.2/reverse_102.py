#!/usr/bin/env python3

def reverse(lst):
   if len(lst) == 0:
      return []
   else:
      return reverse(lst[1:]) + [lst[0]]
