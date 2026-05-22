#!/usr/bin/env python3

import sys

def count_vowels(word):
   count = 0
   vowels = set("aeiou")
   for i in range(len(word)-1):
      if word[i] == word[i+1] and word[i] in vowels:
         count += 1
   return count

max_word = None
max_count = -1
for line in sys.stdin:
   word = line.strip()
   count = count_vowels(word)
   if count > max_count:
      max_word = word
      max_count = count

print(max_word)
