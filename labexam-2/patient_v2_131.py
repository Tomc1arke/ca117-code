#!/usr/bin/env python3

class Patient:
   def __init__(self, name, age, doctor, medications):
      self.name = name
      self.age = age
      self.doctor = doctor
      self.medications = [medicine for medicine in medications]

   def __str__(self):
      medicine = ", ".join(self.medications)
      return f"Name: {self.name}\nAge: {self.age}\nMedications: {medicine}\nDoctor: {self.doctor}"
