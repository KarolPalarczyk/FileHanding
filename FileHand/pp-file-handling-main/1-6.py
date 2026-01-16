def read_from_file(name): #name to puste pudełko (argument). Funkcja nie wie jeszcze, co w nim będzie.
    with open(name, 'r') as file:
        content = file.read() #bierze całą treść pliku i zapisuje ją jako jeden bardzo długi napis
    return content #Funkcja oddaje ten długi tekst, żeby można było go użyć dalej.

# reads the entire file
file_content = read_from_file('countries.txt') #W zmiennej file_content ląduje teraz cały tekst z pliku
                                                #mówisz programowi: "Do pudełka o nazwie name włóż napis 'countries.txt'".


file_lines = file_content.splitlines() #.splitlines() tnie ten jeden długi tekst wszędzie tam, gdzie był "Enter"

# Sort alphabetically
file_lines = sorted(file_lines) #Funkcja sorted() bierze naszą listę krajów i układa je alfabetycznie (od A do Z). Wynik zapisuje z powrotem w file_lines.

# prints the array
for line in file_lines:
    print(line)

    #Na sam koniec pętla for przechodzi przez naszą już posortowaną listę i wypisuje każdy kraj w nowej linii.