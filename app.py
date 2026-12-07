cd ~/flask-api
cat << 'EOF' > app.py
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, World! Maskrenhas Developer"


if __name__ == '__main__':
    app.run(debug=True)
EOF