from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy.orm import relationship
from config import app_active, app_config
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

config = app_config[app_active]

# Se config.APP for None, significa que estamos rodando migrações via CLI
if config.APP is None:
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = config.SQLALCHEMY_DATABASE_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db = SQLAlchemy(app)
    migrate = Migrate(app, db)
else:
    db = SQLAlchemy(config.APP)


class Role(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), unique=True, nullable=False)

    def __repr__(self):
        return self.name


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    date_created = db.Column(db.DateTime, default=db.func.current_timestamp(), nullable=False)
    last_update = db.Column(db.DateTime, onupdate=db.func.current_timestamp(), nullable=True)
    active = db.Column(db.Boolean(), default=True, nullable=True)
    role = db.Column(db.Integer, db.ForeignKey(Role.id), nullable=False)
    funcao = relationship(Role)

    def __repr__(self):
        return '%s - %s' % (self.id, self.username)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def hash_password(self, password):
        try:
            return generate_password_hash(password)
        except Exception as e:
            print("Erro ao criptografar senha %s" % e)

    def verify_password(self, password_no_hash, password_database):
        try:
            # No werkzeug, o hash salvo no banco vai primeiro
            return check_password_hash(password_database, password_no_hash)
        except ValueError:
            return False


class State(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), unique=True, nullable=False)

    def __repr__(self):
        return self.name


class DiseaseState(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), unique=True, nullable=False)

    def __repr__(self):
        return self.name


disease_patient = db.Table(
    'disease_patient',
    db.Column('disease_id', db.Integer, db.ForeignKey('disease.id'), primary_key=True),
    db.Column('patient_id', db.Integer, db.ForeignKey('patient.id'), primary_key=True),
)


class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), unique=True, nullable=False)
    state = db.Column(db.Integer, db.ForeignKey(State.id), nullable=False)
    diseaseState = db.Column(db.Integer, db.ForeignKey(DiseaseState.id), nullable=False)
    estado = relationship(State)
    last_state = db.Column(db.Date, onupdate=db.func.current_date(), nullable=True)
    estadoSaude = relationship(DiseaseState)
    diseases = db.relationship('Disease', secondary=disease_patient, backref=db.backref('patients', lazy=True))

    def __repr__(self):
        return self.name


class Disease(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), unique=True, nullable=False)

    def __repr__(self):
        return self.name