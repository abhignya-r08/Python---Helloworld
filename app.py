from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
      <head><title>Python Hello World</title></head>
      <body style="text-align:center; font-family:Arial,sans-serif;">
        <h1>Hello World!</h1>
        <h2>Welcome to my Python application.</h2>
        <p>Successfully deployed using Azure DevOps CI/CD!</p>
      </body>
    </html>
    """

@app.route("/api")
def api():
    return jsonify({
        "message": "Hello from Python API!",
        "status": "Success"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
