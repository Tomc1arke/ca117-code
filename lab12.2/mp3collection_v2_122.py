#!/usr/bin/env python3

class MP3Track:
   def __init__(self, title, duration, artists):
      self.title = title
      self.duration = duration
      self.artists = [artist for artist in artists]

   def dur(self):
      minutes = self.duration // 60
      seconds = self.duration % 60
      return f"{minutes}:{seconds:02d}"

   def __str__(self):
      artist_list = ", ".join(self.artists)
      return f"Title: {self.title}\nBy: {artist_list}\nDuration: {self.dur()}"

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

   def __add__(self, other):
      combined_collection = MP3Collection()

      for track in self.tracks.values():
         combined_collection.add(track)

      for track in other.tracks.values():
         if track.title not in combined_collection.tracks:
            combined_collection.add(track)
      return combined_collection
