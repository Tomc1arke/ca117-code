#!/usr/bin/env python3

def count(str):
   if str == "":
      return 0
   else:
      return 1 + count(str[1:])
