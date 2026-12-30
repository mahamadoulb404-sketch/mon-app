from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return "Bonjour depuis un conteneur !"



@app.get("/health")
def health():
    return {"status": "kffo"}


@app.get("/name")
def name():
    return "DevOps"
