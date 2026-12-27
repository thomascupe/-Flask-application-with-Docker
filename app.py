
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My Docker Flask App</title>
        </head>
        <body style="text-align:center; font-family:Arial; padding:50px;">
            <h1>Welcome to My Flask Application!</h1>
            <h2>Successfully deployed using Docker.</h2>
            <p>My first Docker container is running!</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
