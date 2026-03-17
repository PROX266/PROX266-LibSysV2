import pickle
import os

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.__status = "доступна"
        self.taken_by = None

    def get_status(self):
        return self.__status

    def set_taken(self, user_name):
        self.__status = "выдана"
        self.taken_by = user_name

    def set_returned(self):
        self.__status = "доступна"
        self.taken_by = None

    def info(self):
        if self.taken_by:
            return f"«{self.title}» — {self.author} (выдана {self.taken_by})"
        else:
            return f"«{self.title}» — {self.author} ({self.__status})"


class User:
    def __init__(self, name):
        self.name = name
        self.books = []

    def take_book(self, book):
        if book.get_status() == "доступна":
            self.books.append(book)
            book.set_taken(self.name)
            print(f"\n{self.name} взял книгу: {book.title}")
        else:
            print(f"\nКнига «{book.title}» уже выдана!")

    def return_book(self, book):
        if book in self.books:
            self.books.remove(book)
            book.set_returned()
            print(f"\n{self.name} вернул книгу: {book.title}")
        else:
            print(f"\nУ вас нет книги «{book.title}»")

    def show_my_books(self):
        if not self.books:
            print(f"\nУ {self.name} нет взятых книг.")
        else:
            print(f"\nКниги {self.name}:")
            for book in self.books:
                print(f"  • {book.title} ({book.author})")


class Person:
    def __init__(self, name):
        self.name = name

    def who_am_i(self):
        return "Я человек"


class Librarian(Person):
    def who_am_i(self):
        return "Я библиотекарь"


class Reader(Person):
    def who_am_i(self):
        return "Я читатель"


DATA_FILE = "library_data.pkl"


def load_data():
    if not os.path.exists(DATA_FILE):
        print("Файл с данными не найден → создаём пустую библиотеку")
        return [], []
    try:
        with open(DATA_FILE, "rb") as f:
            data = pickle.load(f)
            books = data.get("books", [])
            users = data.get("users", [])
            print(f"Загружено {len(books)} книг и {len(users)} пользователей")
            return books, users
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
        print("Запускаем с пустой библиотекой")
        return [], []


def save_data(books, users):
    data = {
        "books": books,
        "users": users
    }
    try:
        with open(DATA_FILE, "wb") as f:
            pickle.dump(data, f)
        print("Данные успешно сохранены")
    except Exception as e:
        print(f"Ошибка сохранения данных: {e}")


def main():
    books, users = load_data()

    while True:
        print("\nКто вы?")
        print("1 — Библиотекарь")
        print("2 — Пользователь")
        print("0 — Выход")
        role = input(">").strip()

        if role == "0":
            save_data(books, users)
            print("До свидания! Данные сохранены.\n")
            break

        # Библиотекарь
        elif role == "1":
            name = input("Ваше имя: ").strip() or "Библиотекарь"
            librarian = Librarian(name)
            print(f"\nДобро пожаловать, {librarian.who_am_i()} ({name})")

            while True:
                print("\nМеню библиотекаря:")
                print("1 — Добавить книгу")
                print("2 — Удалить книгу")
                print("3 — Зарегистрировать читателя")
                print("4 — Показать всех читателей")
                print("5 — Показать все книги")
                print("0 — Назад")
                choice = input(">").strip()

                if choice == "0":
                    break
                elif choice == "1":
                    title = input("Название: ").strip()
                    author = input("Автор: ").strip()
                    if title and author:
                        books.append(Book(title, author))
                        print("Книга добавлена!")
                    else:
                        print("Название и автор обязательны")
                elif choice == "2":
                    if not books:
                        print("Книг пока нет")
                        continue
                    print("\nСписок книг:")
                    for i, b in enumerate(books, 1):
                        print(f"{i}. {b.info()}")
                    num = input("\nНомер книги для удаления (или Enter): ").strip()
                    if num.isdigit() and 1 <= int(num) <= len(books):
                        del books[int(num)-1]
                        print("Книга удалена")
                    else:
                        print("Неверный номер")
                elif choice == "3":
                    name = input("Имя нового читателя: ").strip()
                    if name:
                        users.append(User(name))
                        print(f"Читатель {name} зарегистрирован")
                    else:
                        print("Имя не может быть пустым")
                elif choice == "4":
                    if not users:
                        print("Читателей пока нет")
                    else:
                        print("\nСписок читателей:")
                        for u in users:
                            print(f"• {u.name}")
                elif choice == "5":
                    if not books:
                        print("Книг пока нет")
                    else:
                        print("\nВсе книги:")
                        for b in books:
                            print(f"• {b.info()}")

        # Читатель
        elif role == "2":
            if not users:
                print("\nСначала библиотекарь должен зарегистрировать хотя бы одного читателя!")
                continue

            print("\nЧитатели:")
            for i, u in enumerate(users, 1):
                print(f"{i}. {u.name}")

            num = input("\nВыберите себя (номер): ").strip()
            if not num.isdigit() or not (1 <= int(num) <= len(users)):
                print("Неверный выбор")
                continue

            user = users[int(num)-1]
            reader = Reader(user.name)
            print(f"\nДобро пожаловать, {reader.who_am_i()} ({user.name})")

            while True:
                print("\nМеню читателя:")
                print("1 — Показать доступные книги")
                print("2 — Взять книгу")
                print("3 — Вернуть книгу")
                print("4 — Мои книги")
                print("0 — Назад")
                choice = input(">").strip()

                if choice == "0":
                    break
                elif choice == "1":
                    available = [b for b in books if b.get_status() == "доступна"]
                    if not available:
                        print("\nСейчас нет доступных книг :(")
                    else:
                        print("\nДоступные книги:")
                        for b in available:
                            print(f"• {b.title} — {b.author}")
                elif choice == "2":
                    available = [b for b in books if b.get_status() == "доступна"]
                    if not available:
                        print("\nНет доступных книг")
                        continue
                    print("\nДоступные книги:")
                    for i, b in enumerate(available, 1):
                        print(f"{i}. {b.title} — {b.author}")
                    num = input("\nНомер книги: ").strip()
                    if num.isdigit() and 1 <= int(num) <= len(available):
                        user.take_book(available[int(num)-1])
                    else:
                        print("Неверный номер")
                elif choice == "3":
                    if not user.books:
                        print("\nУ вас нет книг")
                        continue
                    print("\nВаши книги:")
                    for i, b in enumerate(user.books, 1):
                        print(f"{i}. {b.title}")
                    num = input("\nНомер книги для возврата: ").strip()
                    if num.isdigit() and 1 <= int(num) <= len(user.books):
                        user.return_book(user.books[int(num)-1])
                    else:
                        print("Неверный номер")
                elif choice == "4":
                    user.show_my_books()

        else:
            print("Выберите 1, 2 или 0")


if __name__ == "__main__":
    main()