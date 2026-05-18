from flask import Flask
from flask_restful import Api
from flasgger import Swagger
from resources.books import BookListResource, BookResource


def create_app():
    app = Flask(__name__)
    api = Api(app)

    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": "apispec",
                "route": "/apispec.json",
                "rule_filter": lambda rule: True,
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs/",
    }

    swagger_template = {
        "info": {
            "title": "Library API Lab 5",
            "description": "Library API implemented with Flask-RESTful and Flasgger",
            "version": "1.0.0",
        }
    }

    Swagger(app, config=swagger_config, template=swagger_template)

    api.add_resource(BookListResource, "/books")
    api.add_resource(BookResource, "/books/<string:book_id>")

    @app.route("/")
    def root():
        return {"message": "Library API Lab 5 Flask is running"}

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
