#!/usr/bin/env python3

import sys

words = [line.strip() for line in sys.stdin]

words_17 = [word for word in words if len(word) == 17]
words_18 = [word for word in words if len(word) >= 18]
words_4a = [word for word in words if word.lower().count("a") == 4]
words_2q = [word for word in words if word.lower().count("q") >= 2]
words_cie = [word for word in words if "cie" in word.lower()]
words_angle = [word for word in words if sorted(word.lower()) == sorted("angle") and word.lower() != "angle"]

print("Words containing 17 letters:", words_17)
print("Words containing 18+ letters:", words_18)
print("Words with 4 a's:", words_4a)
print("Words with 2+ q's:", words_2q)
print("Words containing cie:", words_cie)
print("Anagrams of angle:", words_angle)
