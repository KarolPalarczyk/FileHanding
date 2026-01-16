original_file = 'healthy_lifestyle.txt' #plik zródłowy
target_file = 'copy_healthy_lifestyle.txt' #nowy plik który zostanie utworzony

with open(original_file) as src: #src zmienna tymaczasowa wewnątrz bloku
    content = src.read() #pobiera plik i zapisuje ją do zmiennej content(znajduje się w ram)

with open(target_file, 'w') as dst: #otwiera drugi plik w trybie zapisu, python stworzy plik jesli nie istnial
    dst.write(content) #ze zmiennej content wlewa tresc nowego pliku