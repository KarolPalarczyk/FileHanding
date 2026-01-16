with open("powers.txt", "w") as file:
    for n in range(1, 101):
        file.write(f"{n}, {n**2}, {n**3}\n")