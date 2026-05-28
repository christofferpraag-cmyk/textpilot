import os
from flask import Flask
from dotenv import load_dotenv

load_dotenv()


def create_app():
    """Application factory for TextPilot.

    Use project-level `templates` and `static` directories (one level up from the
    package) so files placed at the repository root work without being moved.
    """
    # compute absolute paths to project-level static/templates
    package_dir = os.path.dirname(__file__)
    project_root = os.path.abspath(os.path.join(package_dir, os.pardir))
    template_folder = os.path.join(project_root, "templates")
    static_folder = os.path.join(project_root, "static")

    app = Flask(__name__, instance_relative_config=False, static_folder=static_folder, template_folder=template_folder)

    # basic config
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev"),
    )

    # register routes
    from .routes import bp as main_bp

    app.register_blueprint(main_bp)

    return app
