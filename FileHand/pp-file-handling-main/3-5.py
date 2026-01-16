import re

username = input("Username: ")
password = input("Password: ")

username_pattern = r"^[a-z]{6,}$" #sprawdza cały tekst ^ i $, [a-z]: Dozwolone są tylko małe litery alfabetu. {6,}: Nazwa musi mieć minimum 6 znaków. Nie ma górnego limitu.
password_pattern = r"^[A-Za-z0-9_]{8,}$" #Hasło może zawierać duże litery, małe litery, cyfry oraz znak podkreślenia _

username_match = re.match(username_pattern, username) #Funkcja re.match() bierze Twój wzorzec i porównuje go z tym, co wpisał użytkownik.
password_match = re.match(password_pattern, password) #jesli pasuje true

if username_match and password_match:
    print("OK: Username and password are valid.")
else:
    print("Error: Invalid username or password.")