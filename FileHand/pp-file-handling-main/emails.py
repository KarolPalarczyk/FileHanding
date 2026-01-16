import re

def email_sender(text):
    return re.search(r"From:\s*(.+)", text).group(1) #\s* spacja po dwukropku, (.+) dowolny znak, .group(1) zwraca co było wewnatrz nawiasow 

def email_recipient(text):
    return re.search(r"To:\s*(.+)", text).group(1)

def email_subject(text):
    return re.search(r"Subject:\s*(.+)", text).group(1)

def email_body(text):
    return text.split("\n\n", 1)[1] #program szuka enterow, [1] tworzy listę dwóch elementow