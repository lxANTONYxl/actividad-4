from flask import request
from app.extensions import db
from flask_appbuilder import BaseView, expose

from app.models.categoria import Categoria
from app.models.ingrediente import Ingrediente
from app.models.receta import Receta
from app.models.receta_ingrediente import RecetaIngrediente


class ReporteSimpleView(BaseView):

    @expose("/", methods=["GET", "POST"])
    def list(self):
        categorias = db.session.query(Categoria).all()
        categoria_seleccionada = request.form.get('cat_id')
        
        query = db.session.query(Ingrediente)
        
        if categoria_seleccionada and categoria_seleccionada.strip() != "":
            try:
                id_entero = int(categoria_seleccionada)
                
                query = (
                    query.join(RecetaIngrediente, Ingrediente.id == RecetaIngrediente.ingrediente_id)
                    .join(Receta, RecetaIngrediente.receta_id == Receta.id)
                    .filter(Receta.categoria_id == id_entero)
                    .distinct()
                )
            except ValueError:
                pass
        
        ingredientes = query.all()
        
        return self.render_template(
            "reportes.html",
            categorias=categorias,
            seleccionado=categoria_seleccionada,
            ingredientes=ingredientes
        )