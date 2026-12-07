#!/usr/bin/env python3
import sys

current_tower = None
total = 0

for line in sys.stdin:
    tower, count = line.strip().split("\t")
    count = int(count)

    if current_tower == tower:
        total += count
    else:
        if current_tower is not None:
            print(f"{current_tower}\t{total}")
        current_tower = tower
        total = count

if current_tower is not None:
    print(f"{current_tower}\t{total}")
