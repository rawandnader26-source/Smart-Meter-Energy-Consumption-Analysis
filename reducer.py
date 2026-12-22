#!/usr/bin/env python

import sys

current_hour = None
total_energy = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    data = line.split("\t")
    if len(data) == 2:
        hour, energy = data
        energy = float(energy)

        if current_hour == hour:
            total_energy += energy
            count += 1
        else:
            if current_hour is not None:
                print("%s\t%.2f" % (current_hour, total_energy / count))

            current_hour = hour
            total_energy = energy
            count = 1

if current_hour is not None:
    print("%s\t%.2f" % (current_hour, total_energy / count))
