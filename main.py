def main():
    number_read = 1
    number_to_read = 1
    number_planned = 1
    while True:
        input_user = greetings_user()

        if input_user == 1:
            author, book_name, mark = books_read()
            if author is None:
                continue
            else:
                register(author, book_name, mark, number_read)
                number_read += 1

        if input_user == 2:
            author, book_name, mark, move = books_to_read()

            if move == 0 and author is not None:
                register(author, book_name, mark, number_to_read)
                number_to_read += 1

        if input_user == 3:
            author, book_name, mark, move = books_planned()

            if move == 0 and author is not None:
                register(author, book_name, mark, number_planned)
                number_planned += 1

        if input_user == 0:
            print("see you soon")
            break


def greetings_user():
    input_user = 0
    is_valid = True
    while is_valid:
        print("Welcome to the book library\n"
              "What would you like to do?\n"
              "1 - add a read book/view read books\n"
              "2 - add books being read/view books being read\n"
              "3 - add planned books/view planned books\n"
              "0 - exit"
              )
        try:
            input_user = int(input("Enter the corresponding number\n"))
        except ValueError:
            print("Enter a number\n")
            continue

        if input_user in (1, 2, 3, 0):
            is_valid = False
        else:
            print("Enter one of the suggested numbers\n")

    return input_user


def books_read():
    is_valid = True
    f = open("books.txt")

    print("Read books:")
    for line in f:
        if line[:6] == "[read]":
            print(line[6:])

    print("Do you want to add to the list?\n"
          "1 - add a new book\n"
          "0 - exit\n")
    f.close()

    while is_valid:
        try:
            input_user = int(input("Enter the corresponding number\n"))
        except ValueError:
            print("Enter a number\n")
            continue

        if input_user == 1:
            author = input("Enter author - ")
            book_name = input("Enter book title - ")
            return author, book_name, "[read]"
        elif input_user == 0:
            return None, None, None
        else:
            continue


def books_to_read():
    is_valid = True
    f = open('books.txt')

    print("Books being read:\n")
    for line in f:
        if line[:9] == "[to_read]":
            print(line[9:])

    print("Do you want to add or move a book?\n"
          "1 - add a new book\n"
          "2 - mark as read\n"
          "0 - exit\n")

    while is_valid:
        try:
            input_user = int(input("Enter the corresponding number\n"))
        except ValueError:
            print("Enter a number\n")
            continue

        if input_user == 1:
            author = input("Enter author - ")
            book_name = input("Enter book title - ")
            return author, book_name, "[to_read]", 0
        elif input_user == 2:
            move_book("[to_read]", "[read]")
            return None, None, None, 1

        elif input_user == 0:
            return None, None, None, None
        else:
            continue


def books_planned():
    is_valid = True
    f = open("books.txt")

    print("Planned books:\n")

    for line in f:
        if line[:9] == "[planned]":
            print(line[9:])

    f.close()

    print(
        "Do you want to add or move a book?\n"
        "1 - add a new book\n"
        "2 - start reading a book\n"
        "0 - exit"
    )

    while is_valid:
        try:
            input_user = int(input("Enter the corresponding number\n"))
        except ValueError:
            continue

        if input_user == 1:
            author = input("Enter author - ")
            book_name = input("Enter book title - ")
            return author, book_name, "[planned]", 0

        elif input_user == 2:
            move_book("[planned]", "[to_read]")
            return None, None, None, 1

        elif input_user == 0:
            return None, None, None, 0


def register(author, book_name, mark, book_number):
    f = open("books.txt", "r")

    number = book_number
    number_books = book_number + 1
    new_library = []

    found_mark = False

    for line in f:
        new_library.append(line)

        if line[:len(mark)] == mark:
            found_mark = True

            if number != 1:
                number -= 1
            else:
                new_library.append(
                    f"{mark}{number_books})Author - {author}, book - {book_name}\n"
                )
                number = -1

    f.close()

    if not found_mark:
        new_library.append(
            f"{mark}1)Author - {author}, book - {book_name}\n"
        )

    f = open("books.txt", "w")
    f.writelines(new_library)
    f.close()


def move_book(mark_from, mark_to):
    f = open("books.txt")

    books = []

    print("Choose a book:")

    for line in f:
        if line[:len(mark_from)] == mark_from:
            books.append(line)
            print(line[len(mark_from):], end="")

    f.close()

    try:
        number = int(input("\nEnter the book number: "))
    except ValueError:
        return

    selected_line = None

    for line in books:
        pos = line.find(")")
        current_number = int(line[len(mark_from):pos])

        if current_number == number:
            selected_line = line
            break

    if selected_line is None:
        return

    f = open("books.txt")

    new_library = []

    for line in f:
        if line != selected_line:
            new_library.append(line)

    f.close()

    new_library.append(mark_to + selected_line[len(mark_from):])

    f = open("books.txt", "w")
    f.writelines(new_library)
    f.close()

    print("Book moved.")


if __name__ == '__main__':
    main()