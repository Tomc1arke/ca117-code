#!/usr/bin/env python3

class Student:
   def __init__(self, name, tid, modules):
      self.name = name
      self.tid = tid
      self.modules = sorted([module[0] for module in modules])
      self.marks = {module[0]: module[1] for module in modules}

   def average_mark(self):
      total_marks = sum(self.marks.values())
      num_modules = len(self.marks)
      return round(total_marks / num_modules)

   def __str__(self):
      module_list = ", ".join(self.modules)
      average_mark = self.average_mark()
      return f"Name: {self.name}\nID: {self.tid}\nModules: {module_list}\nAverage mark: {average_mark}"
