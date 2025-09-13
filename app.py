from flask import Flask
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
