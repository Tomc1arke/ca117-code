#!/usr/bin/env python3

class Triathlete:
   def __init__(self, name, tid):
      self.name = name
      self.tid = tid

   def __str__(self):
      return f"Name: {self.name}\nID: {self.tid}"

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
