#!/usr/bin/env python3

class Triathlete:
   def __init__(self, name, tid):
      self.name = name
      self.tid = tid
      self.times = {}

   def add_time(self, discipline, time):
      self.times[discipline] = time

   def get_time(self, discipline):
      return self.times.get(discipline)

   def __str__(self):
      race_times = sum(self.times.values())
      return f"Name: {self.name}\nID: {self.tid}\nRace time: {race_times}"
