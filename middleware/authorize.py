from flask import jsonify, g

permissions = {

    "admin": [
        "create",
        "read_all",
        "update",
        "delete",
        "publish",
        "manage_users"
    ],

    "editor": [
        "create",
        "read_all",
        "update",
        "publish"
    ],

    "author": [
        "create",
        "update_own",
        "delete_own_draft"
    ],

    "reader": [
        "read_published"
    ]
}

def authorize(permission):

    def decorator():

        role = g.user["role"]

        allowed = permission in permissions.get(role, [])

        if not allowed:
            return jsonify({
                "message": "Forbidden"
            }), 403

    return decorator
