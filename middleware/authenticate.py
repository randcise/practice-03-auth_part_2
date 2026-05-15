from flask import request, jsonify, g
from models.users import users

def authenticate():

    user_id = request.args.get("userid")

    if not user_id:
        user_id = request.headers.get("userid")

    user = next(
        (u for u in users if str(u["id"]) == str(user_id)),
        None
    )

    if not user:
        return jsonify({
            "message": "Unauthorized"
        }), 401

    g.user = user