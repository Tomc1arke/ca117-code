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

class Circle:
   def __init__(self, centre=None, radius=1):
      if centre is None:
         self.centre = Point()
      else:
         self.centre = centre
      self.radius = radius

   def __str__(self):
      return f"Centre: {self.centre}\nRadius: {self.radius}"

   def __add__(self, other):
      new_radius = self.radius + other.radius
      new_centre = self.centre.midpoint(other.centre)
      return Circle(new_centre, new_radius)
