from book import Book

book1 = Book("Война и мир", "Л.Н.Толстой")
book2 = Book("Евгений Онегин", "А.С. Пушкин")
book3 = Book("Преступление и наказание", "Ф.М. Достоевский")

library = [
    Book("Война и мир", "Л.Н.Толстой"),
    Book("Евгений Онегин", "А.С. Пушкин"),
    Book("Преступление и наказание", "Ф.М. Достоевский")
]

for book in library:
    print("Книга ", book.nameBook, "Автор", book.author)