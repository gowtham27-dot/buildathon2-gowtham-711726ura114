
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to TECHNOVA</h1>
    <p>Your Premium Electronics Shopping Store</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
