#!/usr/bin/env python3

class Meeting:
   def __init__(self, mid, organiser, start, end, attendees=None):
      self.mid = mid
      self.organiser = organiser
      self.start = start
      self.end = end
      self.attendees = attendees if attendees else []

   #def __str__(self):
      #return f"ID: {self.mid}\nOrganised by: {self.organiser}\nWhen: {self.start}-{self.end}"

   def add_attendee(self, attendee):
      self.attendees.append(attendee)

   def dur(self):
      star_hour, start_minute = map(int, self.start.split(":"))
      end_hour, end_minute

   def __str__(self):
      new_attendees = ", ".join(self.attendees)
      return f"ID: {self.mid}\nOrganised by: {self.organiser}\nWhen: {self.start}-{self.end}\nFor: {new_attendees}"
