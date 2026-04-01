import json
import os


JSON_FILE = "resource/library.json"


def load_books():
    try:
        file = open(JSON_FILE, "r", encoding="utf-8")
        books = json.load(file)
        file.close()
        return books
    except FileNotFoundError:

        return []
    except:
        print("Ошибка при загрузке файла!")
        return []


def save_books(books):
    try:
        file = open(JSON_FILE, "w", encoding="utf-8")
        json.dump(books, file, ensure_ascii=False, indent=4)
        file.close()
        print("Данные сохранены!")
    except:
        print("Ошибка при сохранении!")


def get_next_id(books):
    if len(books) == 0:
        return 1
    else:
        max_id = books[0]["id"]
        for book in books:
            if book["id"] > max_id:
                max_id = book["id"]
        return max_id + 1


def show_all_books(books):
    if len(books) == 0:
        print("Библиотека пуста!")
    else:
        print("=" * 70)
        print(f"{'ID':<5} {'Название':<30} {'Автор':<20} {'Год':<6} {'Статус':<10}")
        print("=" * 70)
        for book in books:
            status = "Доступна" if book["available"] else "Выдана"
            print(
                f"{book['id']:<5} {book['title']:<30} {book['author']:<20} {book['year']:<6} {status:<10}"
            )
        print("=" * 70)
    print()


def search_books(books):
    print("Поиск книг:")
    print("1 - Поиск по названию")
    print("2 - Поиск по автору")
    choice = input("Выберите тип поиска (1-2): ")

    search_text = input("Введите текст для поиска: ")
    print()

    found_books = []

    for book in books:
        if choice == "1":

            if search_text.lower() in book["title"].lower():
                found_books.append(book)
        elif choice == "2":

            if search_text.lower() in book["author"].lower():
                found_books.append(book)
        else:
            print("Неверный выбор!")
            return

    if len(found_books) > 0:
        print("Найденные книги:")
        print("=" * 70)
        print(f"{'ID':<5} {'Название':<30} {'Автор':<20} {'Год':<6} {'Статус':<10}")
        print("=" * 70)
        for book in found_books:
            status = "Доступна" if book["available"] else "Выдана"
            print(
                f"{book['id']:<5} {book['title']:<30} {book['author']:<20} {book['year']:<6} {status:<10}"
            )
        print("=" * 70)
    else:
        print("Книги не найдены!")
    print()


def add_book(books):
    print("Добавление новой книги:")

    title = input("Введите название книги: ")
    author = input("Введите автора книги: ")

    try:
        year = int(input("Введите год издания: "))

        new_id = get_next_id(books)

        new_book = {
            "id": new_id,
            "title": title,
            "author": author,
            "year": year,
            "available": True,
        }

        books.append(new_book)
        save_books(books)
        print(f'Книга "{title}" успешно добавлена с ID {new_id}!')

    except ValueError:
        print("Ошибка! Год должен быть числом!")
    print()


def change_status(books):
    try:
        book_id = int(input("Введите ID книги: "))

        found = False
        for book in books:
            if book["id"] == book_id:
                found = True
                current_status = "доступна" if book["available"] else "выдана"
                print(f'Текущий статус книги "{book["title"]}": {current_status}')

                book["available"] = not book["available"]
                new_status = "доступна" if book["available"] else "выдана"

                save_books(books)
                print(f'Статус книги изменен на "{new_status}"!')
                break

        if not found:
            print(f"Книга с ID {book_id} не найдена!")

    except ValueError:
        print("Ошибка! ID должен быть числом!")
    print()


def delete_book(books):
    try:
        book_id = int(input("Введите ID книги для удаления: "))

        found = False
        for i in range(len(books)):
            if books[i]["id"] == book_id:
                found = True
                book_title = books[i]["title"]

                confirm = input(
                    f'Вы уверены, что хотите удалить книгу "{book_title}"? (да/нет): '
                )
                if confirm.lower() == "да":
                    books.pop(i)
                    save_books(books)
                    print(f'Книга "{book_title}" успешно удалена!')
                else:
                    print("Удаление отменено!")
                break

        if not found:
            print(f"Книга с ID {book_id} не найдена!")

    except ValueError:
        print("Ошибка! ID должен быть числом!")
    print()


def export_available_books(books):
    available_books = []

    for book in books:
        if book["available"]:
            available_books.append(book)

    if len(available_books) == 0:
        print("Нет доступных книг для экспорта!")
    else:
        try:
            file = open("available_books.txt", "w", encoding="utf-8")

            file.write("СПИСОК ДОСТУПНЫХ КНИГ\n")
            file.write("=" * 50 + "\n")
            file.write(f"{'ID':<5} {'Название':<30} {'Автор':<20} {'Год':<6}\n")
            file.write("=" * 50 + "\n")

            for book in available_books:
                file.write(
                    f"{book['id']:<5} {book['title']:<30} {book['author']:<20} {book['year']:<6}\n"
                )

            file.write("=" * 50 + "\n")
            file.write(f"Всего доступных книг: {len(available_books)}")

            file.close()
            print(f"Список доступных книг экспортирован в файл available_books.txt!")
            print(f"Найдено доступных книг: {len(available_books)}")

        except:
            print("Ошибка при экспорте!")
    print()


print("=" * 50)
print("СИСТЕМА УЧЕТА КНИГ В БИБЛИОТЕКЕ")
print("=" * 50)
print()


books = load_books()
print(f"Загружено книг: {len(books)}")
print()

while True:
    print("МЕНЮ:")
    print("1 - Просмотр всех книг")
    print("2 - Поиск книг")
    print("3 - Добавление новой книги")
    print("4 - Изменение статуса доступности")
    print("5 - Удаление книги по ID")
    print("6 - Экспорт доступных книг")
    print("7 - Выход")
    print()

    choice = input("Выберите действие (1-7): ")
    print()

    if choice == "1":
        show_all_books(books)

    elif choice == "2":
        search_books(books)

    elif choice == "3":
        add_book(books)
        books = load_books()

    elif choice == "4":
        change_status(books)
        books = load_books()

    elif choice == "5":
        delete_book(books)
        books = load_books()

    elif choice == "6":
        export_available_books(books)

    elif choice == "7":
        print("До свидания!")
        break

    else:
        print("Неверный выбор! Попробуйте еще раз.")
        print()
