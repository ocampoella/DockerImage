from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to Dockerized WebApp Demo!</h1><p>Duo Project Demo of Ortuoste and Usman</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
