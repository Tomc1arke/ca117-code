#!/usr/bin/env python3

class Patient:
   def __init__(self, name, age, doctor):
      self.name = name
      self.age = age
      self.doctor = doctor
      self.vitals = {}

   def __str__(self):
      medicine = ", ".join(self.medications)
      return f"Name: {self.name}\nAge: {self.age}\nDoctor: {self.doctor}"

   def record_vital(self, vital_name, value):
      self.vitals[vital_name] = value

   def get_vital(self, vital_name):
      return self.vitals.get(vital_name, 'N/A')
