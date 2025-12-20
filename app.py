from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# MongoDB connection (LOCAL)
client = MongoClient("mongodb://localhost:27017/")
db = client["flipr_db"]

projects_col = db["projects"]
clients_col = db["clients"]
contacts_col = db["contacts"]
subscribers_col = db["subscribers"]


@app.route("/")
def index():
    projects = projects_col.find()
    clients = clients_col.find()
    return render_template("index.html", projects=projects, clients=clients)


@app.route("/admin")
def admin():
    contacts = contacts_col.find()
    subscribers = subscribers_col.find()
    return render_template("admin.html", contacts=contacts, subscribers=subscribers)


@app.route("/add_project", methods=["POST"])
def add_project():
    image = request.files["image"]
    filename = secure_filename(image.filename)
    image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    projects_col.insert_one({
        "image": filename,
        "name": request.form["name"],
        "description": request.form["description"]
    })
    return redirect("/admin")


@app.route("/add_client", methods=["POST"])
def add_client():
    image = request.files["image"]
    filename = secure_filename(image.filename)
    image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    clients_col.insert_one({
        "image": filename,
        "name": request.form["name"],
        "description": request.form["description"],
        "designation": request.form["designation"]
    })
    return redirect("/admin")


@app.route("/contact", methods=["POST"])
def contact():
    contacts_col.insert_one(dict(request.form))
    return redirect("/")


@app.route("/subscribe", methods=["POST"])
def subscribe():
    subscribers_col.insert_one({"email": request.form["email"]})
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
