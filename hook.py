from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]

# -------------------- GET --------------------

@app.get("/books")
async def read_books(
    category: str | None = None,
    author: str | None = None
):
    results = BOOKS

    if category:
        results = [
            b for b in results
            if b["category"].casefold() == category.casefold()
        ]

    if author:
        results = [
            b for b in results
            if b["author"].casefold() == author.casefold()
        ]

    return results


@app.get("/books/title/{book_title}")
async def read_book_by_title(book_title: str):
    for book in BOOKS:
        if book["title"].casefold() == book_title.casefold():
            return book
    return {"error": "Book not found"}


# -------------------- POST --------------------

@app.post("/books")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    return {"message": "Book created"}


# -------------------- PUT --------------------

@app.put("/books")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i]["title"].casefold() == updated_book["title"].casefold():
            BOOKS[i] = updated_book
            return {"message": "Book updated"}
    return {"error": "Book not found"}


# -------------------- DELETE --------------------

@app.delete("/books/title/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i]["title"].casefold() == book_title.casefold():
            BOOKS.pop(i)
            return {"message": "Book deleted"}
    return {"error": "Book not found"}
