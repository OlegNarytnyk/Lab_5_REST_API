from uuid import uuid4


books = []


class BookRepository:
    def get_all(self, status=None, author=None, sort_by=None, limit=10, offset=0):
        result = books

        if status:
            result = [book for book in result if book["status"] == status]

        if author:
            result = [
                book for book in result
                if book["author"].lower() == author.lower()
            ]

        if sort_by == "title":
            result = sorted(result, key=lambda book: book["title"].lower())

        if sort_by == "year":
            result = sorted(result, key=lambda book: book["year"])

        return result[offset:offset + limit]

    def get_by_id(self, book_id):
        for book in books:
            if book["id"] == book_id:
                return book
        return None

    def create(self, book_data):
        book = {
            "id": str(uuid4()),
            **book_data
        }
        books.append(book)
        return book

    def delete(self, book_id):
        for book in books:
            if book["id"] == book_id:
                books.remove(book)
                break
