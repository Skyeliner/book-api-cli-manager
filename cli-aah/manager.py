import argparse
import requests

API_URL = "http://127.0.0.1:8000"

def add_book(title, author):
    payload = {"title": title, "author": author}
    res = requests.post(f"{API_URL}/books/", json=payload)
    print(res.json())

def list_books(status=None):
    params = {"status": status} if status else {}
    res = requests.get(f"{API_URL}/books/", params=params)
    for book in res.json():
        print(f"{book['title']} by {book['author']} [{book['status']}]")

def update_book(book_id, status=None, rating=None):
    payload = {}
    if status: payload["status"] = status
    if rating: payload["rating"] = rating
    res = requests.patch(f"{API_URL}/books/{book_id}", params=payload)
    print(res.json())

def delete_book(book_id):
    res = requests.delete(f"{API_URL}/books/{book_id}")
    print(res.json())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CLI Reading List Manager")

    subparsers = parser.add_subparsers(dest="command")

    # Add book
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")
    add_parser.add_argument("author")

    # List books
    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("--status", help="Filter by status")

    # Update book
    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("id", type=int)
    update_parser.add_argument("--status", choices=["to-read", "reading", "done"])
    update_parser.add_argument("--rating", type=int)

    # Delete book
    del_parser = subparsers.add_parser("delete")
    del_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        add_book(args.title, args.author)
    elif args.command == "list":
        list_books(args.status)
    elif args.command == "update":
        update_book(args.id, args.status, args.rating)
    elif args.command == "delete":
        delete_book(args.id)
    else:
        parser.print_help()
