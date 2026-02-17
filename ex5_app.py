from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("login.html")

@app.route('/login', methods=['POST'])
def login():
    uname = request.form['uname']
    passwrd = request.form['pass']

    if uname == "ayush" and passwrd == "google":
        return f"Welcome {uname}"

    return "Invalid credentials"

if __name__ == '__main__':
    app.run(debug=True)
