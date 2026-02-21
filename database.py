from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(50))

    password = db.Column(db.String(200))


class Journal(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    text = db.Column(db.Text)

    mood = db.Column(db.String(50))


class Chat(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    message = db.Column(db.Text)

    response = db.Column(db.Text)

    emotion = db.Column(db.String(50))