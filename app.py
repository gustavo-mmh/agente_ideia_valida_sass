from flask import Flask
from routes.ideas import idea_bp
from routes.images import images_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(idea_bp, url_prefix="/idea")
    app.register_blueprint(images_bp, url_prefix="/images")
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, use_reloader=False)
