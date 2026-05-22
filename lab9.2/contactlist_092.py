#!/usr/bin/env python3

class Contact:
   def __init__(self, name, phone, email):
      self.name = name
      self.phone = phone
      self.email = email

   def __str__(self):
      return f"{self.name} {self.phone} {self.email}"

class Contactlist:
   def __init__(self):
      self.d = {}

   def add(self, contact):
      self.d[contact.name] = contact

   def remove(self, name):
      if name in self.d:
         del self.d[name]

   def get(self, name):
      try:
         return self.d[name]
      except KeyError:
         return None

   def __str__(self):
      stringlist = []
      stringlist.append("Contact list")
      stringlist.append("------------")
      for k, v in sorted(self.d.items()):
         stringlist.append("{}".format(v))
      return "\n".join(stringlist)
