from flask import Flask

app = Flask(__name__)

def get_greeting():
    return "Hello, World!"

@app.route("/")
def index():
    return get_greeting()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)
