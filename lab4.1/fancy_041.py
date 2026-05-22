#!/usr/bin/env python3

import sys

filename = sys.argv[1]

contacts = {}

with open(filename, "r") as f:
   for line in f:
      name, phone, email = line.strip().split()
      contacts[name] = {"phone": phone, "email": email}

for line in sys.stdin:
   name = line.strip()
   if name in contacts:
      contact = contacts[name]
      sentence1 = ("Name: ") + (name)
      print(sentence1)
      print(f"Phone: {contact['phone']}")
      print(f"Email: {contact['email']}")
   else:
      other1 = ("Name: ") + (name)
      print(other1)
      print("No such contact")
