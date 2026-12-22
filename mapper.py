#!/usr/bin/env python

import sys

for line in sys.stdin:
    line = line.strip()
    data = line.split(",")

    if len(data) >= 3:
        try:
            hour = data[0].strip().split()[1].split(":")[0]
            zone1 = float(data[1])
            zone2 = float(data[2])
            total = zone1 + zone2
            print("%s\t%f" % (hour, total))
        except (ValueError, IndexError):
            continue
