from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return "Sandbox web app is live."

if __name__ == "__main__":
    app.run(port=5001, debug=True)