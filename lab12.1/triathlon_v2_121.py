#!/usr/bin/env python3

class Triathlete:
   def __init__(self, name, tid):
      self.name = name
      self.tid = tid

   def __str__(self):
      return f"Name: {self.name}\nID: {self.tid}"

def sort_on(t):
   return t.name

class Triathlon:
   def __init__(self):
      self.triathletes = {}

   def add(self, triathlete):
      self.triathletes[triathlete.tid] = triathlete

   def remove(self, tid):
      if tid in self.triathletes:
         del self.triathletes[tid]

   def lookup(self, tid):
      return self.triathletes.get(tid)

   def __str__(self):
      sorted_triathletes = sorted(self.triathletes.values(), key=sort_on)
      return "\n".join(str(triathlete) for triathlete in sorted_triathletes)
