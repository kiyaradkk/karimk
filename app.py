from flask import Flask , render_template  , request , redirect , url_for , flash , session
from pymongo import MongoClient
from bson import ObjectId
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
import os
from dotenv import load_dotenv


load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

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

@app.route('/dashboard' , methods=['GET'])
def submit_page():
    if "user_id" not in session:
        return redirect(url_for('login_page'))
    object_id = ObjectId(session["user_id"])
    user = users.find_one({"_id": object_id})
    if user == None :
        session.pop("user_id", None)
        return redirect(url_for('login_page'))
    else:
        username = user["username"]
        return render_template("dashboard.html" , username=username)

@app.route('/login', methods = ['GET', 'POST'])
def login_page():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = users.find_one({"username": username})
        if user and check_password_hash(user["password"], password):
            session["user_id"] = str(user["_id"])
            return redirect(url_for('submit_page'))
        else:
            flash("Invalid email or password.")
            return redirect(url_for('login_page'))

    return render_template('login.html')

@app.route('/logout' ,  methods = ['GET'])
def logout_page():
    session.pop("user_id", None)
    return redirect(url_for('main_page'))

def check_database():
    try:
        client.admin.command("ping")
        print("MongoDB connected successfully!")
    except Exception as e:
        print("MongoDB connection failed:", e)


check_database()
if __name__ == '__main__':
    app.run(debug=True ,  use_reloader=False)