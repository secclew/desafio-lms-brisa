from flask import Flask
from .extensions import db, login_manager
from .models import User, Book, Ebook
from .admin.routes import admin
from .auth.routes import auth
from .main.routes import main
from flask_migrate import Migrate  # ✅ Import Flask-Migrate

# Inicializa a extensão de migração
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'sua_chave_secreta_aqui'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///livraria.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Inicializa extensões
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)  # ✅ Inicializa Flask-Migrate

    # Define a função user_loader do Flask-Login
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Registrar Blueprints
    app.register_blueprint(admin)
    app.register_blueprint(auth)
    app.register_blueprint(main)

    return app
