#!/usr/bin/env python3

class Meeting:
   def __init__(self, mid, organiser, start, end):
      self.mid = mid
      self.organiser = organiser
      self.start = start
      self.end = end

   def __str__(self):
      Time = f"{self.start}-{self.end}"
      return f"ID: {self.mid}\nOrganised by: {self.organiser}\nWhen: {Time}"

class Schedule:
   def __init__(self):
      self.meetings = {}

   def add(self, meeting):
      self.meetings[meeting.mid] = meeting

   def remove(self, mid):
      if mid in self.meetings:
         del self.meetings[mid]

   def lookup(self, mid):
      return self.meetings.get(mid)
