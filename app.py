from flask import Flask

from routes.articles import article_routes

app = Flask(__name__)

app.register_blueprint(
    article_routes,
    url_prefix="/articles"
)

if __name__ == "__main__":
    app.run(debug=True)
