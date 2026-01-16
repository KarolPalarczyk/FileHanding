filename = input("File name: ")

try: #wykonywanie kodu wewnątrz
    with open(filename) as f:
        text = f.read() #wczytuje plik i zapisuje do zmiennej

    lines = text.splitlines() #szuka tam gdzie enter
    words = text.split() #szuka bialych znakow

    print("Number of lines:", len(lines)) #liczy linie
    print("Number of characters:", len(text)) #liczy znaki
    print("Number of words:", len(words)) #liczy słowa

except FileNotFoundError: #obsługa błędów
    print("Error: File does not exist.")