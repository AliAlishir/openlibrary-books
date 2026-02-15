# 📚 OpenLibrary Books Fetcher

A clean and modular Python CLI application that integrates with the OpenLibrary API, retrieves books by subject, filters publications after the year 2000, and exports the results into a structured CSV file.

---

## 🚀 Features

- Fetch books from the OpenLibrary Search API  
- Filter books published after **2000**  
- Export results to a UTF-8 encoded CSV file  
- Command-line interface with configurable parameters  
- Proper error handling and clean code structure  

---

## 🛠 Technologies Used

- Python 3.11
- requests
- argparse
- csv
- sys

---

## 📡 API Reference

This project uses the official OpenLibrary Search API:

https://openlibrary.org/search.json  

Documentation:  
https://openlibrary.org/developers/api

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/AliAlishir/openlibrary-books.git
cd openlibrary-books
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Default execution
Fetch 50 books related to "computer" (default subject):

```bash
python fetch_books.py
```

---

### Custom subject

```bash
python fetch_books.py --subject science
```

---

### Custom limit

```bash
python fetch_books.py --limit 30
```

---

### Custom output file

```bash
python fetch_books.py --output my_books.csv
```

---

## 📊 Output

The script generates a CSV file containing:

| title | author | year |
|-------|--------|------|
| Book Title | Author Name | 2005 |

Only books with `first_publish_year > 2000` are included.

---

## ⚙️ Project Structure

```
.
├── fetch_books.py
├── requirements.txt
├── README.md
└── books.csv (generated after execution)
```

---

## 🧠 Implementation Details

- Uses `requests` to communicate with the OpenLibrary API.
- Implements exception handling using `try/except` and `sys.exit(1)` for safe termination.
- Utilizes `argparse` to build a flexible CLI interface.
- Writes structured output using Python’s built-in `csv.DictWriter`.

---

## ✅ Example Console Output

```
[Info] Fetching up to 50 books on 'computer'...
[Success] 18 books saved to 'books.csv'
```

---

## 📌 Notes

- Only books with a valid publication year greater than 2000 are included.
- The script safely exits if API requests fail.
- Output encoding is set to UTF-8 to support international characters.
