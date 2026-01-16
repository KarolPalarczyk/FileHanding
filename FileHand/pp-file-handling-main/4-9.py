import csv #modul do obslugi plikow z przecinkami

print("GRAPHIC DESIGNERS")
print("=================")

with open("it_company.csv") as file:
    reader = csv.reader(file) #w tej zmiennej zrobi sie nam lista elementow
    for row in reader:
        first, last, job, email = row
        if job == "Graphic Designer":
            print(f"{last} {first},{email}")