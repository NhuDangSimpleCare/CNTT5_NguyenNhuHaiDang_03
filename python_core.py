raw_books = [ 
{"book_code": "B301", "type": "Công nghệ", "price": 120000, "status": "available"}, 
{"book_code": " b101 ", "type": "Kinh tế", "price": 50000, "status": "available"}, 
{"book_code": "B202", "type": "Văn học", "price": 250000, "status": "borrowed"}, 
{"book_code": "B102", "type": "Kinh tế", "price": 60000, "status": "maintenance"}, 
{"book_code": "B302", "type": "Công nghệ", "price": 150000, "status": "available"} 
] 

def clean_and_validate_books(books=raw_books):
    valid_books = []
    for book in books:
        book_code = str(book.get("book_code", "")).strip().upper()
        if len(book_code) == 4 and book_code[0] == "B" and book_code[1:].isdigit():
            valid_books.append({**book, "book_code": book_code})
    return valid_books

def search_books(books, max_price, status=None):
    results = []
    for book in books:
        if book["price"] <= max_price and (status is None or book["status"] == status):
            results.append(book)
    return results

def sort_books_by_price_desc(books):
    sorted_books = books.copy()
    length = len(sorted_books)
    for i in range(length - 1):
        swapped = False
        for j in range(length - 1 - i):
            if sorted_books[j]["price"] < sorted_books[j + 1]["price"]:
                sorted_books[j], sorted_books[j + 1] = sorted_books[j + 1], sorted_books[j]
                swapped = True
        if not swapped:
            break
    return sorted_books

print("1.1")
print(clean_and_validate_books())
print('\n')

print("1.2")
print(search_books(raw_books, 50_000, "available"))
print('\n')

print("1.3")
print(sort_books_by_price_desc(raw_books))
print('\n')
