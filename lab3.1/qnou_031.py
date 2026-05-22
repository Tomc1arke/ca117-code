#!/usr/bin/env python3

import sys

words = [line.strip() for line in sys.stdin]

words_q = [word for word in words if "q" in word.lower() and not "qu" in word.lower()]

print("Words with q but no u:", words_q)
