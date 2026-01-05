# app.py
from t3 import create_app

app = create_app("config.DevConfig")

if __name__ == "__main__":
    app.run(debug=True)
