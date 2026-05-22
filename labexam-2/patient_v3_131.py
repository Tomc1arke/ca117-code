 #!/usr/bin/env python3

class Patient:
   def __init__(self, name, age, doctor, medications=None):
      self.name = name
      self.age = age
      self.doctor = doctor
      #self.medications = [medication for medication in medications]
      self.medications = medications if medications else []

   def add_medication(self, medication):
      self.medications.append(medication)

   def __str__(self):
      medicine = ", ".join(self.medications)
      return f"Name: {self.name}\nAge: {self.age}\nMedications: {medicine}\nDoctor: {self.doctor}"
