from flask import Flask 

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to Siddhi Sondkar's Cloud Portfolio</h1><p>Hosted live on Micorsoft Azure!</p>"
