#!/usr/bin/env python3

class Point:
   def __init__(self, x=0, y=0):
      self.x = x
      self.y = y

   def midpoint(self, other):
      first_co = ((self.x + other.x) / 2)
      second_co = ((self.y + other.y) / 2)
      return Point(first_co, second_co)

   def __str__(self):
      return f"({self.x:.1f}, {self.y:.1f})"
