###
# Reads the entire contents of a file
#
def read_from_file(name): #name to nazwa pliku, którego chcemy otworzyć
    with open(name) as file: #with automatycznie zamyka nam program(bezpieczenstwo), ass file nadajemy nazwę temu plikowi
        content = file.read() #czyta cały tekst i zapisuje go jako jeden cały string
    return content #funkcja zwraca tekst, będziemy mogli go przypisać do zmiennej

#WYWOŁANIE FUNKCJI
file_content = read_from_file('car_park.txt') #Wywołuje funkcję, otwiera plik, czyts go i zapisuje do zmiennej
file_lines = file_content.splitlines() #dzieli tekst tam gdzie są entery i tworzy listę 

# calculates the total number of cars parked
total = 0 #zlicza sumę
for line in file_lines: #bierze każda linie po kolei
    total += int(line) #dodaje liczbę do sumy i zamienia stringa na inta

print('Total cars parked:', total)


#Używam parametru name, żeby funkcja była uniwersalna.
#Dzięki temu mogę wczytać dowolny plik, a nie tylko jeden konkretny.
#name pozwala przekazać nazwę pliku z zewnątrz funkcji.