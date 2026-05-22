#!/usr/bin/env python3

class Patient:
   def __init__(self, name, age, doctor, medications):
      self.name = name
      self.age = age
      self.doctor = doctor
      self.medications = [medication for medication in medications]

   def __str__(self):
      medicine = ", ".join(self.medications)
      return f"Name: {self.name}\nAge: {self.age}\nMedications: {medicine}\nDoctor: {self.doctor}"

class Ward:
   def __init__(self):
      self.patients = []

   def add(self, patient):
      self.patients.append(patient)

   def get_patients_by_med(self, medication):
       patients_with_med = [patient for patient in self.patients if medication in patient.medications]
       return patients_with_med
