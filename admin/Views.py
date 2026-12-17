from flask import redirect
from flask_admin import AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user

from model import db, State, Disease, DiseaseState


class HomeView(AdminIndexView):
    extra_css = [
        'https://cdnjs.cloudflare.com/ajax/libs/Chart.js/2.9.3/Chart.min.css',
        '/static/css/home.css',
    ]
    extra_js = [
        'https://cdnjs.cloudflare.com/ajax/libs/Chart.js/2.9.3/Chart.min.js',
        '/static/js/chart.js',
    ]

    @expose('/')
    def index(self):
        states = db.session.execute(db.select(State)).scalars().all()
        diseases = db.session.execute(db.select(Disease)).scalars().all()
        estadoSaude = db.session.execute(db.select(DiseaseState)).scalars().all()

        return self.render(
            'home.html',
            states=states,
            diseases=diseases,
            estadoSaude=estadoSaude,
        )

    def is_accessible(self):
        # return current_user.is_authenticated
        return True

    # def inaccessible_callback(self, name, **kwargs):
        # if current_user.is_authenticated:
        #     return redirect('/admin')
        # return redirect('/login')



class GenericView(ModelView):
    def is_accessible(self):
        #return current_user.is_authenticated
        return  True

    # def inaccessible_callback(self, name, **kwargs):
    #     if current_user.is_authenticated:
    #         return redirect('/admin')
    #     return redirect('/login')


class UserView(GenericView):
    column_exclude_list = ['password']
    form_excluded_columns = ['last_update']

    form_widget_args = {
        'password': {
            'type': 'password'
        }
    }

    def on_model_change(self, form, model, is_created):
        if 'password' in form and form.password.data:
            # Evita criptografar novamente o hash já salvo ao editar outros campos
            if not form.password.data.startswith(('scrypt:', 'pbkdf2:')):
                model.set_password(form.password.data)
