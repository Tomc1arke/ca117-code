#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()
max_length = max(len(line.strip() for line in lines)

for line in lines:
   centered_lines = f"{line.strip():^{max_length}}"
   print(centered_lines)
