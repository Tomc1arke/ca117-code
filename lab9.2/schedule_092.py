#!/usr/bin/env python3

class Meeting:
   def __init__(self, hour, minute, duration):
      self.hour = hour
      self.minute = minute
      self.duration = duration

   def __str__(self):
      return f"0{self.hour}:0{self.minute} ({self.duration} minutes)"

class Schedule:
   def __init__(self):
      self.s = {}

   def add(self, meet):
      self.s[meet.name] = meet

   def __str__(self):
      slist = []
      slist.append("Schedule")
      slist.append("--------")
      for k, v in sorted(self.s.items()):
         slist.append("{}".format(v))
      return "\n".join(slist)
