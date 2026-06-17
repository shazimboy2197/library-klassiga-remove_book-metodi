class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title):
        self.books.append(title)

    def remove_book(self, title):
        if title in self.books:
            self.books.remove(title)
        else:
            print("Kitob mavjud emas.")

    def view_books(self):
        print("Kitoblar:")
        for book in self.books:
            print(book)


library = Library()
library.add_book("Kitob 1")
library.add_book("Kitob 2")
library.add_book("Kitob 3")

library.view_books()

library.remove_book("Kitob 2")

library.view_books()
```

Kodda `Library` klassi yaratilib, `add_book()` metodidan orqali kitoblar ro'yxatiga qo'shish imkoniyati berilgan. `remove_book()` metodidan orqali ro'yxatdan kitob olib tashlash imkoniyati berilgan. `view_books()` metodidan orqali ro'yxatdagi kitoblar ko'rsatiladi.
