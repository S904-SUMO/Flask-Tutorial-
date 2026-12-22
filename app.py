
# # from flask import Flask
# # from uuid import UUID
# # app = Flask(__name__)

# # @app.route("/")
# # def home():
# #     return "Home Page"

# # @app.route("/user/<string:name>")
# # def user(name):
# #   return f"User ID: {name}"

# # @app.route("/price/<float:amount>")
# # def price(amount):
# #   return f"Price: {amount}"

# # @app.route("/files/<path:file_path>")
# # def files(file_path):
# #   return file_path

# # @app.route("/student/<uuid:user_id>")
# # def student(user_id):
# #   return str(user_id)

# # if __name__ == "__main__":
# #     app.run(debug=True)

# # from flask import Flask, request
# # app = Flask(__name__)

# # @app.route("/")
# # def home():
# #   return "Home Page"

# # if__name__ == "__main__":
# #   app.run(debug=True)


# # from flask import Flask, request
# # app = Flask(__name__)
# # @app.route("/search")
# # def search():
# #   name = request.args.get("name", "Guest")
# #   course = request.args.get("course", "Unknown")
# #   return f"{name} is learning {course}"

# # if __name__ == "__main__":
# #   app.run(debug = True)


# # from flask import Flask, request

# # app = Flask(__name__)

# # @app.route("/")
# # def home():
# #   return "<h5>Welcome to Flask</h5>"

# # if __name__ == "__main__":
# #    app.run(debug=True)

# from flask import Flask, request

# app = Flask(__name__)

# @app.route("/")
# def home():
#   return """
# <html>
# <head><title>Mamta Kumari</title></head>
# <body>
# <h1>Mamta</h1>
# </body>
# </html>"""

# if __name__ == "__main__":
#    app.run(debug=True)
  
  
# from flask import Flask
# from uuid import UUID
# app = Flask(__name__)

# @app.route("/")
# def home():
#     return "Home Page"

# @app.route("/user/<string:name>")
# def user(name):
#   return f"User ID: {name}"

# @app.route("/price/<float:amount>")
# def price(amount):
#   return f"Price: {amount}"

# @app.route("/files/<path:file_path>")
# def files(file_path):
#   return file_path

# @app.route("/student/<uuid:user_id>")
# def student(user_id):
#   return str(user_id)

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, request
# app = Flask(__name__)

# @app.route("/")
# def home():
#   return "Home Page"

# if__name__ == "__main__":
#   app.run(debug=True)


# from flask import Flask, request
# app = Flask(__name__)
# @app.route("/search")
# def search():
#   name = request.args.get("name", "Guest")
#   course = request.args.get("course", "Unknown")
#   return f"{name} is learning {course}"

# if __name__ == "__main__":
#   app.run(debug = True)


# from flask import Flask, request

# app = Flask(__name__)

# @app.route("/")
# def home():
#   return "<h5>Welcome to Flask</h5>"

# if __name__ == "__main__":
#    app.run(debug=True)

# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def home():
#   name ="Mamta"
#   course = "Flask"
#   city = "Delhi"
#   age = 21
#   return render_template("index.html", name = name,course = course, city = city, age = age)

# if __name__ == "__main__":
#    app.run(debug=True)


# from flask import Flask, render_template

# app = Flask(__name__)
# @app.route("/")
# def home():
#   is_logged_in = True
#   marks = 95
#   return render_template("index.html", is_logged_in = is_logged_in, marks = marks)

# if __name__ == "__main__":
#   app.run(debug=True)
   
   
   
# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def home():
#   courses = [
#     "Python",
#     "Flask",
#     "React", "Django"
#   ]
  
#   student = {"name": "Mamta", "course": "Flask","city": "Delhi"}
#   return render_template("index.html", courses = courses, student =student)

# if __name__ == "__main__":
#   app.run(debug=True)


# from flask import Flask, render_template, request
# app = Flask(__name__)

# @app.route("/")
# def home():
#   return render_template("index.html")

# @app.route("/about")
# def about():
#   return render_template("about.html")

# @app.route("/contact", methods=["GET", "POST"])
# def contact():
#   if request.method == 'POST':
#     name = request.form.get("name","").strip()
#     email = request.form.get("email","").strip()
#     age = request.form.get("age","").strip()
    
#     # print("Name:",name)
#     # print("Email:",email)
#     # print("Message:",message)
#     if not name:
#       return "Name is Required"
#     if not email:
#       return "Email is Required"
#     if not age:
#       return "Age is Required"
#     if not age.isdigit():
#       return "Age Must be a Number"
#     age = int(age)
#     return "Registration Successfully"
#   return render_template("contact.html")

# # @app.route("/search")
# # def search():
# #   query = request.args.get("query")
# #   return f" You searched for: {query}"
# if __name__ == "__main__":
#   app.run(debug=True)




# from flask import Flask, render_template, request, flash, redirect, url_for, session
# import os
# from dotenv import load_dotenv
# from users.routes import users_bp
# load_dotenv()

# app = Flask(__name__)

# app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

# app.secret_key = "change-this-in-prod"

# UPLOAD_FOLDER = "uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# @app.route("/upload", methods=["GET", "POST"])
# def upload():

#     if request.method == "POST":

#         file = request.files.get("file")

#         if not file:
#             return "Please select a file!"

#         if file.filename == "":
#             return "Please select a file!"

#         file.save(
#             os.path.join(UPLOAD_FOLDER, file.filename)
#         )

#         return "File Uploaded Successfully!"

#     return render_template("upload.html")
    
# @app.errorhandler(404)
# def page_not_found(error):
#   return render_template("404.html"),404

# @app.errorhandler(500)
# def internal_server_error(error):
#   return render_template("500.html"),500

# # @app.route("/test")
# # def test_500():
# #   result = 10/0
# #   return str(result)
# # Login Route
# @app.route("/login")
# def login():
#     session["username"] = "Mamta"
#     return redirect(url_for("dashboard"))


# # Dashboard Route
# @app.route("/dashboard")
# def dashboard():

#     username = session.get("username")

#     if not username:
#         return "Please Login First!"

#     return f"Welcome, {username}"


# # Logout Route
# @app.route("/logout")
# def logout():

#     session.pop("username", None)

#     return "Logout Successfully!"


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/about")
# def about():
#     return render_template("about.html")


# @app.route("/contact", methods=["GET", "POST"])
# def contact():

#     if request.method == "POST":

#         name = request.form.get("name", "").strip()
#         email = request.form.get("email", "").strip()
#         age = request.form.get("age", "").strip()

#         if not name:
#             flash("Name is Required!", "danger")
#             return redirect(url_for("contact"))

#         if not email:
#             flash("Email is Required!", "danger")
#             return redirect(url_for("contact"))

#         if not age:
#             flash("Age is Required!", "danger")
#             return redirect(url_for("contact"))

#         if not age.isdigit():
#             flash("Age Must be a Number!", "danger")
#             return redirect(url_for("contact"))

#         age = int(age)

#         flash("Registration Successfully!", "success")

#     return render_template("contact.html")


# if __name__ == "__main__":
#     app.run(debug=True)


# from flask import Flask,render_template, request, redirect, url_for, flash, session
# import os
# from dotenv import load_dotenv
# from users.routes import users_bp
# from products.routes import products_bp

# load_dotenv()

# app = Flask(__name__)

# app.register_blueprint(users_bp)
# app.register_blueprint(products_bp)

# @app.route("/")
# def home():
#     return "Home"

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, request, jsonify, render_template
# from flask_sqlalchemy import SQLAlchemy

# app = Flask(__name__)

# # Database Configuration
# app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# db = SQLAlchemy(app)


# # User Model
# class User(db.Model):
#     __tablename__ = "users"

#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(120), nullable=False)
#     age = db.Column(db.Integer)


# # Home Route
# @app.route("/")
# def home():
#     return "Flask + SQLite + SQLAlchemy is working!"


# # Create User (POST)
# @app.route("/create-user", methods=["POST"])
# def create_user():

#     data = request.get_json()

#     name = data.get("name")
#     email = data.get("email")
#     age = data.get("age")

#     user = User(
#         name=name,
#         email=email,
#         age=age
#     )

#     db.session.add(user)
#     db.session.commit()

#     return jsonify({
#         "message": "User Created Successfully!",
#         "user_id": user.id
#     })


# # Get All Users (GET - JSON)
# @app.route("/get-user", methods=["GET"])
# def get_users():

#     users = User.query.all()

#     users_data = []

#     for user in users:
#         users_data.append({
#             "id": user.id,
#             "name": user.name,
#             "email": user.email,
#             "age": user.age
#         })

#     return jsonify(users_data)


# # Display All Users (HTML)
# @app.route("/users1")
# def users():

#     users = User.query.all()

#     return render_template("user.html", users=users)


# # Get Single User by ID
# @app.route("/users/<int:id>", methods=["GET"])
# def get_user(id):

#     user = db.get_or_404(User, id)

#     return jsonify({
#         "id": user.id,
#         "name": user.name,
#         "email": user.email,
#         "age": user.age
#     })

# @app.route("/users/<int:id>", methods=["PATCH"])
# def updated_user(id):
#     data = request.get_json()
#     user = db.get_or_404(User, id)
#     if "name" in data:
#         user.name = data["name"]
#     if "email" in data:
#         user.email = data["email"]
#     if "age" in data:
#         user.age = data["age"]
#     db.session.commit()
#     return jsonify({
#         "message":"User Updated Successfully!",
#         "user":{
#             "id":user.id,
#             "name":user.name,
#             "email":user.email,
#             "age":user.age
#         }
#     })
         

# @app.route("/users/<int:id>", methods=["DELETE"])
# def delete_user(id):
#     user = User.query.get_or_404(id)
#     db.session.delete(user)
#     db.session.commit()
    
#     return jsonify({
#         "message":"User deleted Successfully"
#     }), 200

# # Run Application
# if __name__ == "__main__":

#     with app.app_context():
#         db.create_all()

#     app.run(debug=True)


from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from dotenv import load_dotenv
from urllib.parse import quote_plus
import os


load_dotenv()
app = Flask(__name__)

DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD"))
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = (
    f"mysql+pymysql://"
    f"{DB_USERNAME}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


app.config["SQLALCHEMY_DATABASE_URI"]=DATABASE_URL

db = SQLAlchemy(app)

class User(db.Model):
    __tablename__ = "users"
    
    id = db.Column(
        db.Integer,
        primary_key=True
    )
    name = db.Column(
        db.String(100),
        nullable=False
    )
    email = db.Column(
        db.String(120),
        nullable=False
    )
    age = db.Column(
        db.Integer
    )
    orders = db.relationship(
    "Order",
    backref="user",
    lazy=True
)

class Order(db.Model):
    __tablename__ = "orders"
    id = db.Column(
        db.Integer,
        primary_key=True
    )
    
    product = db.Column(
        db.String(100),
        nullable=False
    )
    amount = db.Column(
        db.Float,
        nullable=False
    )
    
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

@app.route("/")
def home():
    return "Flask + MySQL is working ! "

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    age = data.get("age")
    
    user = User(
        name=name,
        email=email,
        age=age
    )
    db.session.add(user)
    db.session.commit()
    
    return jsonify({
        "message": "User Created Successfully!",
        "user_id": user.id
    }),201
    
@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    product = data.get("product")
    amount = data.get("amount")
    user_id = data.get("product")    
    
    order = Order(
        product=product,
        amount= amount,
        user_id = user_id
    )
    db.session.add(order)
    db.session.commit()
    return jsonify({
        "message":"Order Created Successfully !",
        "order_id":order.id
    }),201
    
@app.route("/users/<int:user_id>/orders", methods=["GET"])
def get_user_orders(user_id):
    user = db.get_or_404(User,user_id)
    orders = user.orders
    orders_data = []
    for order in orders:
        orders_data.append({
            "id":order.id,
            "product":order.product,
            "amount":order.amount
        })
        return jsonify({
            "user":user.name,
            "orders":orders_data
        })
        

@app.route("/db-test")
def db_test():
    result = db.session.execute(
        text("SELECT 1")
    )
    value = result.scalar()
    return f"MySQL connected Fine ! Result : {value}"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
    
