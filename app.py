from flask import Flask , render_template  , request

app = Flask(__name__)

@app.route('/')
def main_page():
    return render_template('index.html')

@app.route('/register')
def register_page():
    return render_template('register.html')

@app.route('/dashboard' , methods=['POST'])
def submit_page():
    username = request.form.get('username')
    return render_template("dashboard.html" , username=username)



if __name__ == '__main__':
    app.run(debug=True)