file_name = "it_company.csv"

with open(file_name) as file:
    next(file, None) # pomijamy nagłówek
    lines = [next(file, None) for _ in range(5)] # pobieramy 5 linii

    if lines[0] is None:
        # jeśli plik jest pusty, nic nie rób
        pass 
    
    for line in lines: #program przechodzi przez 5 lini
        if line:
            print(line, end='') #sprawdza czy linia faktycznie ma tekst czy jest pusta

    input("\nPress Enter key...")