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
