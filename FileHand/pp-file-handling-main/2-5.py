shopping_list = 'shopping_list.txt'

def add_product(file_name, product_name):
    with open(file_name, 'a') as file: #tryb a czyli append - dopisywanie 
        file.write(product_name + "\n") #zapisuje w kolejnej linicje

product = "" #pusty tekst zeby petla mogla wystartowad
while product != "0": #rob to co pozniej poki ktos nie wpisze 0
    product = input("Enter product name (0 stops): ") #to co wpisze napisze sie do zmiennej 
    if product == "0":
        break #natychamistowe zakonczenie petli
    else:
        add_product(shopping_list, product) #jesli dopiszemy np chleb idzie do definicji funkcji i zapisuje ją do pliku i nasz obiekt 