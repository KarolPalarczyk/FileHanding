import re #cwyrażeń regularnych

with open("files.txt") as file:
    for line in file: #czyta linijka po linijce
        name = line.strip() #usuwa \n i spacje z poczatka i konca
        if re.search(r"\.[A-Za-z0-9]{4}$", name): #\. kropka, [A-Za-z0-9] - litery duze, male i cyfry, $: Oznacza koniec tekstu
            print(name)