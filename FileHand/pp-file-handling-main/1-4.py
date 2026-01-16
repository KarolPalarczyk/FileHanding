###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file: #Funkcja ta prosi system operacyjny o dostęp do pliku.Musi on znajdować się w tym samym folderze co Twój skrypt
    for line in file:
        print(line, end="")

        #r oznacza read (odczyt). Plik zostanie otwarty tylko do czytania, nie możesz w nim nic zmienić.
        #as filr Nadajesz otwartemu plikowi tymczasową nazwę (zmienną) file, której będziesz używać wewnątrz bloku kodu.
        #with: Gwarantuje, że po zakończeniu operacji plik zostanie poprawnie zamknięty. To bardzo ważne – otwarte pliki "blokują" zasoby systemowe.