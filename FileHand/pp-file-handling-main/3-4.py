import re #IMPORT MODUŁU regex

email_file = 'report.txt'

with open(email_file, "r", encoding="utf-8") as file:
    email = file.read() #program wczytuje całą treść pliku do jednej zmiennej

pattern = r"\d+(?:\.\d+)?" #szuka \d+ cyfry, \. szuka kropki, ? złapie 10.50

amounts = re.findall(pattern, email) #przeszukuje tekst, i wyciąga z niego co pasuje do wzorca
#stworzy nam tablice

total = 0
for amount in amounts:
    total += float(amount)

print("Total spent:", total)