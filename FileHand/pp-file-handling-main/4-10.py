import csv

with open("clothing.csv") as file:
    reader = csv.reader(file)
    next(reader, None) # skip headers
    for row in reader:
        _id, name, cat, size, color, price, stock = row
        if float(price) < 60 and int(stock) < 40:
            print(row)