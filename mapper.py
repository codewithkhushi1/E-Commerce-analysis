#!/usr/bin/env python
import sys
import csv

reader = csv.reader(sys.stdin)

for data in reader:
    try:
        # Skip header
        if data[0] == "Ship Mode":
            continue

        category = data[7]
        sales = float(data[9])

        print("%s\t%s" % (category, sales))
    except:
        continue