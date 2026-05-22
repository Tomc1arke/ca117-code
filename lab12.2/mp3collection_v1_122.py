#!/usr/bin/env python3

class MP3Track:
   def __init__(self, title, duration):
      self.title = title
      self.duration = duration
      #self.artists = [artist for artist in artists]

   def dur(self):
      minutes = self.duration // 60
      seconds = self.duration % 60
      return f"{minutes}:{seconds:02d}"

   def __str__(self):
      #artist_list = ", ".join(self.artists)
      return f"Title: {self.title}\nnDuration: {self.dur()}"

class MP3Collection:
   def __init__(self):
      self.tracks = {}

   def add(self, track):
      self.tracks[track.title] = track

   def remove(self, title):
      if title in self.tracks:
         del self.tracks[title]

   def lookup(self, title):
      return self.tracks.get(title)
 
