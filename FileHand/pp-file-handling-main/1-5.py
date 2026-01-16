###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file:
    for i, line in enumerate(file):       #emuerate bierze dane z pliku np. polska, generuje do niech kolejny numer i skleja to w jedna paczke np. 1. Polska
        print(f"{i+1}. {line}", end="")  #Ponieważ programiści liczą od 0, dodajemy 1, aby pierwszy kraj na liście miał numer "1", a nie "0"

        #i: To licznik (indeks), który domyślnie zaczyna się od 0.
        #line: To faktyczna treść linijki tekstu z pliku. (Polska)