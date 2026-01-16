from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route('/home/')
def home():
    return render_template('home.html')

@app.route('/home/next')
def next():
    return render_template('next.html')

if __name__ == "__main__":
    app.run(debug=True,host="0.0.0.0", port=5000)