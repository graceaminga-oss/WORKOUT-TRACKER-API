from flask import Flask
from server.config import db, migrate
from server.models import Exercise, Workout, WorkoutExercise

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate.init_app(app, db)


@app.route("/")
def home():
    return {"message": "Workout API is running!"}


if __name__ == "__main__":
    app.run(debug=True)