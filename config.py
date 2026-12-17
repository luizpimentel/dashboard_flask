import os


class Config():
    CSRF_ENABLED = True # Traz segurança aos formulários
    SECRET_KEY = '172006010710949916' # Necessária para continuidade do projeto
    TEMPLATES_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)),'templates')
    ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
    APP = None

class DevelopmentConfig(Config):
    DEBUG = True
    IP_HOST = 'localhost'
    PORT_HOST = 8000
    URL_MAIN = f'http://{IP_HOST}:{PORT_HOST}'
    SQLALCHEMY_DATABASE_URI = (
        'mysql+mysqlconnector://luizpimentel:123456@localhost:3306/dashboard_flask'
    )


class TestingConfig(Config):
    pass

app_config = {
    'development': DevelopmentConfig(),
    'testing': None
}

app_active = os.getenv('FLASK_ENV')
if app_active is None:
    app_active = 'development'