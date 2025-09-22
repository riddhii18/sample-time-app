from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return "Welcome! Try visiting /time to see the current time."

@app.route('/time')
def get_time():
    return f"Current time is: {datetime.now()}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
