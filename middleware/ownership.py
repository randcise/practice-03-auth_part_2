from flask import jsonify, g
from models.articles import articles

def check_ownership(article_id):

    article = next(
        (a for a in articles if a["id"] == int(article_id)),
        None
    )

    if not article:
        return None, (
            jsonify({"message": "Article not found"}),
            404
        )

    user = g.user

    # admin/editor можуть все
    if user["role"] in ["admin", "editor"]:
        return article, None

    # author лише свої
    if (
        user["role"] == "author"
        and article["author_id"] == user["id"]
    ):
        return article, None

    return None, (
        jsonify({"message": "Not your article"}),
        403
    )
