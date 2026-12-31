from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return "Bonjour depuis un conteneur v2 !"



@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/name")
def name():
    return "DevOps"
