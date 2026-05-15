from flask import Blueprint, jsonify, g

from middleware.authenticate import authenticate
from middleware.authorize import authorize
from middleware.ownership import check_ownership

from models.articles import articles

article_routes = Blueprint("articles", __name__)

# GET ARTICLES
@article_routes.route("/", methods=["GET"])
def get_articles():

    auth = authenticate()

    if auth:
        return auth

    user = g.user

    # admin/editor бачать всі
    if user["role"] in ["admin", "editor"]:
        return jsonify(articles)

    # author бачить published + свої
    if user["role"] == "author":

        own_articles = [
            a for a in articles
            if (
                a["status"] == "published"
                or a["author_id"] == user["id"]
            )
        ]

        return jsonify(own_articles)

    # reader тільки published
    published = [
        a for a in articles
        if a["status"] == "published"
    ]

    return jsonify(published)

# CREATE ARTICLE
@article_routes.route("/", methods=["POST"])
def create_article():

    auth = authenticate()

    if auth:
        return auth

    check = authorize("create")()

    if check:
        return check

    return jsonify({
        "message": "Article created"
    })

# UPDATE ARTICLE
@article_routes.route("/<int:id>", methods=["PUT"])
def update_article(id):

    auth = authenticate()

    if auth:
        return auth

    article, error = check_ownership(id)

    if error:
        return error

    return jsonify({
        "message": "Article updated"
    })

# PUBLISH ARTICLE
@article_routes.route("/<int:id>/publish", methods=["PATCH"])
def publish_article(id):

    auth = authenticate()

    if auth:
        return auth

    check = authorize("publish")()

    if check:
        return check

    return jsonify({
        "message": "Article published"
    })

# DELETE ARTICLE
@article_routes.route("/<int:id>", methods=["DELETE"])
def delete_article(id):

    auth = authenticate()

    if auth:
        return auth

    article = next(
        (a for a in articles if a["id"] == id),
        None
    )

    if not article:
        return jsonify({
            "message": "Article not found"
        }), 404

    user = g.user

    # admin може все
    if user["role"] == "admin":
        return jsonify({
            "message": "Deleted by admin"
        })

    # author лише свій draft
    if (
        user["role"] == "author"
        and article["author_id"] == user["id"]
        and article["status"] == "draft"
    ):
        return jsonify({
            "message": "Draft deleted"
        })

    return jsonify({
        "message": "Cannot delete"
    }), 403