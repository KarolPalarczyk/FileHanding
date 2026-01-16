import csv

def save_books_by_genre(genre, output_filename):
    with open("books.csv") as src, open(output_filename, "w") as dst:
        reader = csv.reader(src)
        for row in reader:
            if row[2] == genre:
                dst.write(",".join(row) + "\n")

save_books_by_genre("Fantasy", "books_fantasy.txt")
save_books_by_genre("Historical", "books_historical.txt")
save_books_by_genre("Romance", "books_romance.txt")
save_books_by_genre("Classic", "books_classic.txt")