def read_from_file(name): #name to parametr – czyli zmienna, do której trafia nazwa pliku.
    with open(name) as file: #nadajesz otwartemu plikowi nazwę file
        content = file.read()
    return content

file_content = read_from_file('pets.txt') #otwiera plik pets.txt, czyta go w całości, zapisuje tekst do zmiennej file_lines
file_lines = file_content.splitlines()

total_words = 0

for line in file_lines:
    print(line)
    total_words += len(line.split())   #dzieli linię na słowa, domyślnie rozdziela po spajach. Len liczy ile jest elementów na liście
    #dodaje liczbę słów w tej lini do sumy

print("Total words:", total_words)