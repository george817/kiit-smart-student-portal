from flask import Flask
from app.models import db
import os

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev'  # Change this in production
    
    # Configure SQLite Database
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'portal.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize the database
    db.init_app(app)
    
    # Create tables
    with app.app_context():
        db.create_all()

    # Register Blueprints
    from app.routes.chatbot import chatbot_bp
    from app.routes.resume import resume_bp
    from app.routes.planner import planner_bp

    app.register_blueprint(chatbot_bp)
    app.register_blueprint(resume_bp)
    app.register_blueprint(planner_bp)

    from flask import render_template
    @app.route('/')
    def index():
        return render_template('index.html')

    return app
