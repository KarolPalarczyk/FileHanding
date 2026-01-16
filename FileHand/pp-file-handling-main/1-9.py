file_name = 'it_company.csv' #przechowuje nazwe pliku
job_title = 'Software Engineer' #słowo klucz

with open(file_name) as file: #otwiera plik o nazwie przypisanej zmiennej
    number = 1 #licznik, który będzie zliczał znaleziony zawód
    for line in file: #czyta plik linijka po linijce, nie odrazu cały
        if job_title in line: #sprawdza czy zawód znajduje sie w aktualnie czytanej linicje
            print(number, line.strip()) #strip usuwa białe znaki
            number += 1 #zwiększa licznik o jeden jesli znajdzie