# Book Library

A simple console application written in Python for managing your personal book library.

## Features

* Add books that have been read
* Add books that are currently being read
* Add books planned for future reading
* Move books between categories:

  * Planned → To Read
  * To Read → Read
* Store all data in a text file (`books.txt`)
* View books in each category

## Project Structure

```text
project/
│
├── main.py
├── books.txt
└── README.md
```

## Categories

The application uses three book statuses:

* `[planned]` — books you plan to read
* `[to_read]` — books you are currently reading
* `[read]` — books you have finished reading

## How to Run

1. Make sure Python 3 is installed.
2. Create an empty file named `books.txt` in the project directory.
3. Run the application:

```bash
python main.py
```

## Example Menu

```text
Welcome to the book library

What would you like to do?

1 - add a read book/view read books
2 - add books being read/view books being read
3 - add planned books/view planned books
0 - exit
```

## Data Storage

Books are stored in `books.txt` using the following format:

```text
[planned]1)Author - George Orwell, book - 1984
[to_read]1)Author - J.R.R. Tolkien, book - The Hobbit
[read]1)Author - Harper Lee, book - To Kill a Mockingbird
```

## Technologies

* Python 3
* File handling
* Functions
* Loops and conditions
* Exception handling

## Future Improvements

* Automatic renumbering after moving books
* Delete books
* Edit book information
* Search by title or author
* Save ratings and reviews
* Export data to CSV or JSON

## Author

Created as a practice project for learning Python fundamentals and file management.
# Book-library
# Book-library
# Book-library
