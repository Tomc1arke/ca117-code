#!/usr/bin/env python3

class MP3Track:
   def __init__(self, title, duration, artists):
      self.title = title
      self.duration = duration
      self.artists = [artist for artist in artists]

   def __str__(self):
      artist_list = ", ".join(self.artists)
      return f"Title: {self.title}\nBy: {artist_list}\nDuration: {self.duration}"
