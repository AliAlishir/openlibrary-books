import requests
import csv
import argparse
import sys

API_URL = "https://openlibrary.org/search.json"

def fetch_books(subject: str, limit: int = 50):
    """
    Fetch books from OpenLibrary API based on subject and limit.
    """
    params = {"q": f"subject:{subject}", "limit": limit}
    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"[Error] Failed to fetch data: {e}")
        sys.exit(1)

    data = response.json()
    books = data.get("docs", [])

    # فیلتر کتاب‌های بعد از سال 2000
    filtered_books = [
        {
            "title": book.get("title", "N/A"),
            "author": ", ".join(book.get("author_name", ["Unknown"])),
            "year": book.get("first_publish_year", "N/A")
        }
        for book in books
        if book.get("first_publish_year") and book["first_publish_year"] > 2000
    ]

    return filtered_books

def save_to_csv(books: list, filename: str = "books.csv"):
    """
    Save list of books to CSV file.
    """
    if not books:
        print("[Info] No books to save.")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "author", "year"])
        writer.writeheader()
        writer.writerows(books)

    print(f"[Success] {len(books)} books saved to '{filename}'")

def main():
    parser = argparse.ArgumentParser(description="Fetch books from OpenLibrary API")
    parser.add_argument("--subject", type=str, default="computer", help="Book subject to search")
    parser.add_argument("--limit", type=int, default=50, help="Number of books to fetch")
    parser.add_argument("--output", type=str, default="books.csv", help="CSV filename for output")

    args = parser.parse_args()

    print(f"[Info] Fetching up to {args.limit} books on '{args.subject}'...")
    books = fetch_books(args.subject, args.limit)
    save_to_csv(books, args.output)

if __name__ == "__main__":
    main()
