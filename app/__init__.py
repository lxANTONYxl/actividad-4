from flask import Flask

#from flask_appbuilder.extensions import db
from .extensions import appbuilder,db


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object("config")
    db.init_app(app)
    with app.app_context():
        appbuilder.init_app(app, db.session)
        from app.models.categoria import Categoria
        from app.models.ingrediente import Ingrediente
        db.create_all()

        from app.views import CategoriaView, IngredienteView
        appbuilder.add_view(CategoriaView, "Categorias", icon="fa-envelope", category="Recetas")
        appbuilder.add_view(IngredienteView, "Ingredientes", icon="fa-envelope", category="Recetas")
    return app
