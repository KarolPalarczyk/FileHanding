import re #(regular expressions).

text = input("Enter text: ")
pattern = r"[aeiouAEIOU]" #szuka pojedyncze litery wymienionych z nawiasów
vowels = re.findall(pattern, text) #re.findall: To funkcja, która "przesiewa" Twój tekst przez zdefiniowany wcześniej wzorzec.
print("Number of vowels:", len(vowels))