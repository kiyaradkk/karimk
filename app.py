from flask import Flask , render_template  , request , redirect , url_for , flash
from pymongo import MongoClient
from werkzeug.security import generate_password_hash

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["karimk"]
users = db["users"]

@app.route('/')
def main_page():
    return render_template('index.html')

@app.route('/register' , methods=['GET', 'POST'])
def register_page():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        hashed_password = generate_password_hash(password)
        existing_user = users.find_one({"email": email})

        if existing_user:
            flash("This account already exists. Please log in.")
            return redirect(url_for('login_page'))

        else:
            users.insert_one({
                "username": username,
                "email": email,
                "password": hashed_password
            })

            flash("Registration successful! Please log in.")
            return redirect(url_for('login_page'))


    return render_template('register.html')

@app.route('/dashboard' , methods=['POST'])
def submit_page():
    username = request.form.get('username')
    return render_template("dashboard.html" , username=username)

@app.route('/login')
def login_page():
    return render_template('login.html')

def check_database():
    try:
        client.admin.command("ping")
        print("MongoDB connected successfully!")
    except Exception as e:
        print("MongoDB connection failed:", e)

app.secret_key = "a-random-secret-for-local-development"

check_database()
if __name__ == '__main__':
    app.run(debug=True ,  use_reloader=False)