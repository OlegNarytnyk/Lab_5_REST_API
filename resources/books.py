from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from schemas.book import BookCreateSchema
from services.book_service import BookService


service = BookService()
book_create_schema = BookCreateSchema()


class BookListResource(Resource):
    def get(self):
        """
        Get all books
        ---
        tags:
          - Books
        parameters:
          - name: status
            in: query
            type: string
            enum: [available, issued]
          - name: author
            in: query
            type: string
          - name: sort_by
            in: query
            type: string
            enum: [title, year]
          - name: limit
            in: query
            type: integer
            default: 10
          - name: offset
            in: query
            type: integer
            default: 0
        responses:
          200:
            description: List of books
        """
        status = request.args.get("status")
        author = request.args.get("author")
        sort_by = request.args.get("sort_by")
        limit = request.args.get("limit", default=10, type=int)
        offset = request.args.get("offset", default=0, type=int)

        if limit < 1 or limit > 100:
            return {"message": "limit must be between 1 and 100"}, 400

        if offset < 0:
            return {"message": "offset must be greater than or equal to 0"}, 400

        books = service.get_books(
            status=status,
            author=author,
            sort_by=sort_by,
            limit=limit,
            offset=offset,
        )

        return books, 200

    def post(self):
        """
        Create a book
        ---
        tags:
          - Books
        parameters:
          - in: body
            name: body
            required: true
            schema:
              type: object
              required:
                - title
                - author
                - description
                - status
                - year
              properties:
                title:
                  type: string
                  example: Clean Code
                author:
                  type: string
                  example: Robert Martin
                description:
                  type: string
                  example: Book about writing clean code
                status:
                  type: string
                  enum: [available, issued]
                  example: available
                year:
                  type: integer
                  example: 2008
        responses:
          201:
            description: Book created
          400:
            description: Validation error
        """
        json_data = request.get_json()

        if not json_data:
            return {"message": "JSON body is required"}, 400

        try:
            data = book_create_schema.load(json_data)
        except ValidationError as error:
            return {"errors": error.messages}, 400

        book = service.create_book(data)
        return book, 201


class BookResource(Resource):
    def get(self, book_id):
        """
        Get book by ID
        ---
        tags:
          - Books
        parameters:
          - name: book_id
            in: path
            required: true
            type: string
        responses:
          200:
            description: Book found
          404:
            description: Book not found
        """
        book = service.get_book(book_id)

        if not book:
            return {"message": "Book not found"}, 404

        return book, 200

    def delete(self, book_id):
        """
        Delete book by ID
        ---
        tags:
          - Books
        parameters:
          - name: book_id
            in: path
            required: true
            type: string
        responses:
          204:
            description: Book deleted or already absent
        """
        service.delete_book(book_id)
        return "", 204
