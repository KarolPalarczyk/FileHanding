seven_wonders = [
    "Great Wall of China",
    "Petra",
    "Christ the Redeemer",      #lista która przechowuje dane
    "Machu Picchu",
    "Chichen Itza",
    "Roman Colosseum",
    "Taj Mahal"
]

file_name = 'seven_wonders.txt'

# Sort
seven_wonders = sorted(seven_wonders) #uklada elementy alfabetycznue

# Write
with open(file_name, 'w') as file:
    for item in seven_wonders: #bierze po kolei element z posortowanej listy i nazywa ją tymczasową zmienna item
        file.write(item + "\n") #wyisuje nazwę i wymusza przejście do nowej lini