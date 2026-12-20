from flask import Flask , render_template  , request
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
            return "This email already exists. Please log in."
        else:
            users.insert_one({
                "username": username,
                "email": email,
                "password": hashed_password
            })
            return "Registration successful!"

    return render_template('register.html')

@app.route('/dashboard' , methods=['POST'])
def submit_page():
    username = request.form.get('username')
    return render_template("dashboard.html" , username=username)

def check_database():
    try:
        client.admin.command("ping")
        print("MongoDB connected successfully!")
    except Exception as e:
        print("MongoDB connection failed:", e)

check_database()
if __name__ == '__main__':
    app.run(debug=True ,  use_reloader=False)