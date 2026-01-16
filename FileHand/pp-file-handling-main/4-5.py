from emails import * #importujemy wszystkie funkcje

with open("email.txt") as file:
    content = file.read() #wczytuje to i zapisuje do zmiennej

print(email_sender(content)) #printy wywołują funkcje
print(email_recipient(content))
print(email_subject(content))
print(email_body(content))