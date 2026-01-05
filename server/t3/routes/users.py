
from flask import Blueprint, request, jsonify
from t3.extensions import db
from t3.models import User

bp = Blueprint("users", __name__, url_prefix="/users")


@bp.get("")
def list_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])


@bp.post("")
def create_user():
    data = request.get_json() or {}
    username = data.get("username")
    email = data.get("email")

    if not username or not email:
        return jsonify({"error": "username and email are required"}), 400

    # basic uniqueness check
    if User.query.filter((username == username) | (email == email)).first():
        return jsonify({"error": "username or email already exists"}), 400

    user = User(username=username, email=email)
    db.session.add(user)
    db.session.commit()

    return jsonify(user.to_dict()), 201


@bp.get("/<int:user_id>")
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())


@bp.put("/<int:user_id>")
@bp.patch("/<int:user_id>")
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json() or {}

    if "username" in data:
        user.username = data["username"]
    if "email" in data:
        user.email = data["email"]

    db.session.commit()
    return jsonify(user.to_dict())


@bp.delete("/<int:user_id>")
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return "", 204
