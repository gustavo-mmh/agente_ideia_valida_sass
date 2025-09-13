import os

# Estrutura de diretórios e arquivos
structure = {
    "app.py": """from flask import Flask
from routes.captions import captions_bp
from routes.images import images_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(captions_bp, url_prefix="/captions")
    app.register_blueprint(images_bp, url_prefix="/images")
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
""",
    "requirements.txt": """flask>=2.0.0
langchain>=0.1.0
google-generativeai>=0.3.0
ffmpeg-python>=0.2.0
cloudinary>=1.33.0
python-dotenv>=1.0.0
requests>=2.31.0
""",
    "config.py": "# Configurações globais, ex: chaves de API\n",
    "agents": {
        "__init__.py": "",
        "caption_agent.py": "# Agente para gerar legendas\n",
        "image_agent.py": "# Agente para processar imagens\n",
    },
    "services": {
        "__init__.py": "",
        "openai_service.py": "# Integração com OpenAI (se precisar)\n",
        "cloudinary_service.py": "# Integração com Cloudinary\n",
        "ffmpeg_service.py": "# Manipulação de vídeos com ffmpeg\n",
    },
    "routes": {
        "__init__.py": "",
        "captions.py": """from flask import Blueprint, request, jsonify
captions_bp = Blueprint("captions", __name__)

@captions_bp.route("/", methods=["POST"])
def criar_legenda():
    data = request.get_json()
    texto = data.get("texto", "roupa infantil")
    return jsonify({"legenda": f"Legenda gerada para: {texto}"})
""",
        "images.py": """from flask import Blueprint, request, jsonify
images_bp = Blueprint("images", __name__)

@images_bp.route("/", methods=["POST"])
def processar_imagem():
    return jsonify({"status": "Imagem processada"})
""",
    },
    "database": {
        "__init__.py": "",
        "models.py": "# Modelos do banco de dados\n",
    },
    "utils": {
        "__init__.py": "",
        "file_utils.py": "# Funções auxiliares para arquivos\n",
    },
    "tests": {
        "__init__.py": "",
        "test_caption_agent.py": "# Testes para caption_agent\n",
        "test_image_agent.py": "# Testes para image_agent\n",
    },
    "Makefile": """# Nome do ambiente virtual
VENV = venv
PYTHON = $(VENV)/bin/python
PIP = $(VENV)/bin/pip

init:
\tpython3 -m venv $(VENV)

install:
\t$(PIP) install -r requirements.txt

update:
\t$(PIP) install --upgrade -r requirements.txt

run:
\tFLASK_APP=app.py FLASK_ENV=development $(PYTHON) -m flask run

test:
\t$(PYTHON) -m unittest discover -s tests

clean:
\trm -rf __pycache__ */__pycache__ .pytest_cache .coverage *.pyc *.pyo *.pyd
""",
    "setup.py": """from setuptools import setup, find_packages

setup(
    name="agente_ideia_valida_saas",
    version="0.1.0",
    description="Micro SaaS para automação de edição de imagens e legendas com Flask e IA",
    author="Seu Nome",
    author_email="seuemail@example.com",
    packages=find_packages(exclude=["tests*"]),
    include_package_data=True,
    install_requires=[
        "flask>=2.0.0",
        "langchain>=0.1.0",
        "google-generativeai>=0.3.0",
        "cloudinary>=1.33.0",
        "ffmpeg-python>=0.2.0"
    ],
    entry_points={
        "console_scripts": [
            "agente_ideia_valida_saas=app:create_app",
        ],
    },
    python_requires=">=3.8",
)
"""
}


def create_structure(base_path, structure):
    for name, content in structure.items():
        path = os.path.join(base_path, name)
        if isinstance(content, dict):  # é pasta
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:  # é arquivo
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)


if __name__ == "__main__":
    # Usa a pasta atual
    base_dir = os.getcwd()
    create_structure(base_dir, structure)
    print("✅ Estrutura do projeto criada com sucesso em:", base_dir)
