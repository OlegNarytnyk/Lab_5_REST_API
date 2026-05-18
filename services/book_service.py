from repository.book_repository import BookRepository


repository = BookRepository()


class BookService:
    def get_books(self, status=None, author=None, sort_by=None, limit=10, offset=0):
        return repository.get_all(status, author, sort_by, limit, offset)

    def get_book(self, book_id):
        return repository.get_by_id(book_id)

    def create_book(self, book_data):
        return repository.create(book_data)

    def delete_book(self, book_id):
        repository.delete(book_id)
