#!/usr/bin/env python3

class Point:
   def __init__(self, x=0, y=0):
      self.x = x
      self.y = y

   def distance(self, other):
      distance = (((other.x - self.x) ** 2) + (other.y - self.y) ** 2) ** 0.5
      return distance

   def __str__(self):
      return f"({self.x:.1f}, {self.y:.1f})"
