#!/usr/bin/env python3

import sys

filename = sys.argv[1]

contacts = {}

with open(filename, "r") as f:
   for line in f:
      name, phone = line.strip().split()
      contacts[name] = phone

for line in sys.stdin:
   name = line.strip()
   if name in contacts:
      sentence1 = ("Name: ") + (name)
      print(sentence1)
      sentence2 = ("Phone: ") + (contacts[name])
      print(sentence2)
   else:
      other1 = ("Name: ") + (name)
      print(other1)
      print("No such contact")
