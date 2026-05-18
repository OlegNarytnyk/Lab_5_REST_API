from marshmallow import Schema, fields, validate


class BookCreateSchema(Schema):
    title = fields.String(required=True, validate=validate.Length(min=1, max=100))
    author = fields.String(required=True, validate=validate.Length(min=1, max=100))
    description = fields.String(required=True, validate=validate.Length(min=1, max=500))
    status = fields.String(required=True, validate=validate.OneOf(["available", "issued"]))
    year = fields.Integer(required=True, validate=validate.Range(min=1000, max=2026))


class BookSchema(BookCreateSchema):
    id = fields.String(required=True)
