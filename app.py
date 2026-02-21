from flask import Flask, render_template, request, redirect, session

from chatbot import chatbot_response
from emotion_model import detect_emotion

from database import db, User, Journal, Chat

from werkzeug.security import generate_password_hash, check_password_hash

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt


app = Flask(__name__)

app.secret_key="mentalai"


app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///mental_health.db'

db.init_app(app)

with app.app_context():

    db.drop_all()

    db.create_all()
# Home
@app.route('/')
def home():

    return redirect('/login')


# Register
@app.route('/register',methods=['GET','POST'])

def register():

    if request.method=="POST":

        username=request.form['username']

        password=request.form['password']

        password=generate_password_hash(password)

        user=User(

        username=username,

        password=password

        )

        db.session.add(user)

        db.session.commit()

        return redirect('/login')

    return render_template("register.html")


# Login
@app.route('/login',methods=['GET','POST'])

def login():

    if request.method=="POST":

        username=request.form['username']

        password=request.form['password']

        user=User.query.filter_by(

        username=username

        ).first()


        if user and check_password_hash(user.password,password):

            session['user']=username

            return redirect('/dashboard')

        else:

            return "Wrong Login"


    return render_template("login.html")


# Logout
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')


# Dashboard
@app.route('/dashboard')

def dashboard():

    if 'user' not in session:

        return redirect('/login')


    chats=Chat.query.all()

    journals=Journal.query.all()


    return render_template(

    "dashboard.html",

    chats=chats,

    chat_count=len(chats),

    journal_count=len(journals)

    )


# Chatbot
@app.route('/chatbot')

def chatbot():

    return render_template("chatbot.html")


# Bot Response
@app.route('/get')

def get_bot():

    msg=request.args.get("msg","")


    response=chatbot_response(msg)

    emotion=detect_emotion(msg)


    chat=Chat(

    message=msg,

    response=response,

    emotion=emotion

    )


    db.session.add(chat)

    db.session.commit()


    return response+" Emotion:"+emotion


# Journal
@app.route('/journal')

def journal():

    return render_template("journal.html")


# Save Journal
@app.route('/save_journal',methods=['POST'])

def save_journal():

    text=request.form['text']

    mood=detect_emotion(text)


    entry=Journal(

    text=text,

    mood=mood

    )


    db.session.add(entry)

    db.session.commit()

    return redirect('/dashboard')


# History
@app.route('/history')

def history():

    chats=Chat.query.all()

    return render_template(

    "history.html",

    chats=chats

    )


# Mood Graph
@app.route('/graph')

def graph():

    journals=Journal.query.all()


    mood_values=[]


    for j in journals:

        if j.mood=="Happy":
            mood_values.append(5)

        elif j.mood=="Neutral":
            mood_values.append(3)

        elif j.mood=="Sad":
            mood_values.append(1)

        else:
            mood_values.append(2)


    plt.figure()

    plt.plot(mood_values)

    plt.savefig("static/graph.png")

    plt.close()


    return render_template("graph.html")


app.run(debug=True)