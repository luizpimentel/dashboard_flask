import datetime
from flask import Flask, request, redirect, render_template, Response, json
from flask_login import LoginManager, login_user, logout_user
from flask_bootstrap import Bootstrap4

from admin.Admin import start_views
from model import db, User
# from forms import LoginForm
import controllers as ctrl


def create_app(config):
    app = Flask(__name__)

    login_manager = LoginManager()
    login_manager.init_app(app)

    app.secret_key = config.SECRET_KEY
    app.config.from_object(config)
    app.config.from_pyfile('config.py')
    app.config['SQLALCHEMY_DATABASE_URI'] = config.SQLALCHEMY_DATABASE_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    config.APP = app

    start_views(app, db)
    Bootstrap4(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))


    @app.after_request
    def after_request(response):
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
        response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE, OPTIONS')
        return response

    @app.route('/')
    def index():
        return 'oi'

    return app