from flask import Blueprint, request, jsonify
images_bp = Blueprint("images", __name__)

@images_bp.route("/", methods=["POST"])
def processar_imagem():
    return jsonify({"status": "Imagem processada"})
