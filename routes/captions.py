from flask import Blueprint, request, jsonify
captions_bp = Blueprint("captions", __name__)

@captions_bp.route("/", methods=["POST"])
def criar_legenda():
    data = request.get_json()
    texto = data.get("texto", "roupa infantil")
    return jsonify({"legenda": f"Legenda gerada para: {texto}"})
