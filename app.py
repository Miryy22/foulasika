from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World, voici mon premier déploiement cloud avec Flask"
