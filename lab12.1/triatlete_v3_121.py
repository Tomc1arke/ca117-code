#!/usr/bin/env python3

class Triathlete:
   def __init__(self, name, tid):
      self.name = name
      self.tid = tid
      self.times = {}

   def add_time(self, discipline, time):
      self.times[discipline] = time

   def get_time(self, discipline):
      return self.times[discipline]

   def total_time(self):
      return sum(self.times.values())

   def __str__(self):
      return f'Name: {self.name}\nID: {self.tid}\nRace time: {self.times.value()}'

   def __eq__(self, other):
      return self.total_time() == other.total_time()

   def __lt__(self, other):
      return self.total_time() < other.total_time()

   def __gt__(self, other):
      return self.total_time() > other.total_time()
