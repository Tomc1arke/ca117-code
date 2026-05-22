#!/usr/bin/env python3

def swap_keys_values(d):
   newdic = {}
   for k, v in d.items():
      newdic[v] = k
   return newdic
