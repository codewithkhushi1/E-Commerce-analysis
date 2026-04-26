import sys

current_category = None
total = 0

for line in sys.stdin:
    line = line.strip()
    category, sales = line.split('\t')
    sales = float(sales)

    if current_category == category:
        total += sales
    else:
        if current_category:
            print("%s\t%s" % (current_category, total))
        current_category = category
        total = sales

if current_category:
    print("%s\t%s" % (current_category, total))