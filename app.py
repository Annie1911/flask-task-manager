from flask import Flask
from route import register_routes


app = Flask(__name__)

register_routes(app)

@app.route('/')
def home ():
    return "Bienvenue dans Task Manager API "


if __name__ == "__main__":
    app.run(debug=True)




    