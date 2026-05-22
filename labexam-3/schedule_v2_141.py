#!/usr/bin/env python3

class Meeting:
   def __init__(self, mid, organiser, start, end, attendees=None):
      self.mid = mid
      self.organiser = organiser
      self.start = start
      self.end = end
      self.attendees = attendees if attendees else []

   def add_attendees(self, attendee):
      self.attendees.append(attendee)

   def __str__(self):
      new_attendees = ", ".join(self.attendees)
      Time = f"{self.start}-{self.end}"
      return f"ID: {self.mid}\nOrganised by: {self.organiser}\nWhen: {Time}\nFor: {new_attendees}"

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

   def clash(self):
      attendees_set = set()
      clash_set = set()

      for meeting in self.meetings.values():
         for attendee in meeting.attendees:
            if attendee in attendees_set:
               clash_set.add(attendee)
            else:
               attendees_set.add(attendee)
      return list(clash_set)
