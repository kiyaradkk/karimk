from flask import Flask , render_template

app = Flask(__name__)

@app.route('/')
def main_page():
    return render_template('index.html')
@app.route('/register')
def register_page():
    return render_template('register.html')
app.run(debug=True)