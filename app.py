from flask import Flask, render_template, request, redirect, url_for, session, flash
from api import Api
from db import database

app = Flask(__name__)
app.secret_key = "supersecretkey"   # Required for sessions

dbo = database()
nlp_api = Api()

@app.route('/')
def index():
    session['logged_in'] = 0
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/perform_registration', methods=['POST'])
def perform_registration():
    name = request.form.get('user_ka_name')
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')
    response = dbo.insert(name, email, password)
    if response:
        return render_template('login.html', message="Registration successful, login to move forward")
    else:
        return render_template('register.html', message="Email already exists, login to move forward")

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    response = dbo.search(email, password)
    if response:
        session['logged_in'] = 1
        session['user'] = email
        return redirect(url_for('profile'))
    else:
        return render_template('login.html', message="Invalid email or password")

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

@app.route('/profile')
def profile():
    if session.get('logged_in') == 1:
        return render_template('profile.html', user=session.get('user'))
    else:
        return redirect('/')

@app.route('/ner')
def ner():
    if session.get('logged_in') == 1:
        return render_template('ner.html')
    else:
        return redirect('/')

@app.route('/perform_ner', methods=['POST'])
def perform_ner():
    if session.get('logged_in') != 1:
        return redirect('/')
    para = request.form.get('para')
    searched = "programming languages"
    response = nlp_api.ner(para, searched)
    return render_template('ner.html', result=response)

@app.route('/lang_detect')
def lang_detect():
    if session.get('logged_in') == 1:
        return render_template('lang_detect.html')
    else:
        return redirect('/')

@app.route('/perform_lang_detect', methods=['POST'])
def perform_lang_detect():
    if session.get('logged_in') != 1:
        return redirect('/')
    para = request.form.get('para')
    response = nlp_api.lang_detect(para)
    formatted_result = []
    if "languages" in response:
        for lang_dict in response["languages"]:
            for lang, score in lang_dict.items():
                formatted_result.append(f"{lang.upper()} → {round(score * 100, 2)}% confidence")
    return render_template('lang_detect.html', result=formatted_result)

@app.route('/sentiment')
def sentiment():
    if session.get('logged_in') == 1:
        return render_template('sentiment_analysis.html')
    else:
        return redirect('/')

@app.route('/perform_senti_analysis', methods=['POST'])
def perform_senti_analysis():
    if session.get('logged_in') != 1:
        return redirect('/')
    para = request.form.get('para')
    response = nlp_api.senti_analysis(para)
    return render_template('sentiment_analysis.html', result=response)

@app.route('/summarization')
def summarization():
    if session.get('logged_in') == 1:
        return render_template('summarization.html')
    else:
        return redirect('/')

@app.route('/perform_summarization', methods=['POST'])
def perform_summarization():
    if session.get('logged_in') != 1:
        return redirect('/')
    para = request.form.get('para')
    response = nlp_api.summarization(para)
    return render_template('summarization.html', result=response)

@app.route('/headline')
def headline():
    if session.get('logged_in') == 1:
        return render_template('headline.html')
    else:
        return redirect('/')

@app.route('/perform_headline', methods=['POST'])
def perform_headline():
    if session.get('logged_in') != 1:
        return redirect('/')
    para = request.form.get('para')
    response = nlp_api.headline(para)
    return render_template('headline.html', result=response)

@app.route('/semantic')
def semantic():
    if session.get('logged_in') == 1:
        return render_template('semantic.html')
    else:
        return redirect('/')

@app.route('/perform_semantic', methods=['POST'])
def perform_semantic():
    if session.get('logged_in') != 1:
        return redirect('/')
    para1 = request.form.get('para1')
    para2 = request.form.get('para2')
    response = nlp_api.semantic(para1, para2)
    return render_template('semantic.html', result=response)

@app.route('/grammar_correction')
def grammar_correction():
    if session.get('logged_in') == 1:
        return render_template('grammer_correction.html')
    else:
        return redirect('/')

@app.route('/perform_grammar_correction', methods=['POST'])
def perform_grammar_correction():
    if session.get('logged_in') != 1:
        return redirect('/')
    para = request.form.get('para')
    response = nlp_api.grammar_correction(para)
    return render_template('grammer_correction.html', result=response)


if __name__ == "__main__":
    app.run(debug=True)
