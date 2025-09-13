from flask import Blueprint, request, jsonify
from agents.idea_agent import generate_idea

idea_bp = Blueprint("idea", __name__)

@idea_bp.route("/", methods=["POST"])
def make_an_idea():
    data = request.get_json()
    prompt = data.get("prompt", "automação para e-commerce de roupa infantil")
    resultado = generate_idea(prompt)
    return jsonify({"ideia": resultado})


