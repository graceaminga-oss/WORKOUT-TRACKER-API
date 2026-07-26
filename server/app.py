from datetime import datetime
from flask import Flask, jsonify, request
from server.config import db, migrate, ma
from server.models import Exercise, Workout, WorkoutExercise
from server.schemas import (
    exercise_schema,
    exercises_schema,
    workout_schema,
    workouts_schema,
    workout_exercise_schema,
    workout_exercises_schema
)

app = Flask(__name__)

import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'app.db')}"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate.init_app(app, db)
ma.init_app(app)


@app.route("/")
def home():
    return {"message": "Workout API is running!"}

@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()
    return exercises_schema.dump(exercises), 200

@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    return exercise_schema.dump(exercise), 200

@app.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json()

    try:
        exercise = Exercise(
            name=data["name"],
            category=data["category"],
            equipment_needed=data["equipment_needed"]
        )

        db.session.add(exercise)
        db.session.commit()

        return exercise_schema.dump(exercise), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    db.session.delete(exercise)
    db.session.commit()

    return "", 204

@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()

    return workouts_schema.dump(workouts), 200

@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = db.session.get(Workout, id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    return workout_schema.dump(workout), 200

@app.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json()

    try:
        workout = Workout(
            date=datetime.strptime(data["date"], "%Y-%m-%d").date(),
            duration_minutes=data["duration_minutes"],
            notes=data.get("notes")
        )

        db.session.add(workout)
        db.session.commit()

        return workout_schema.dump(workout), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = db.session.get(Workout, id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()

    return "", 204

@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):
    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    data = request.get_json()

    try:
        workout_exercise = WorkoutExercise(
            workout=workout,
            exercise=exercise,
            sets=data["sets"],
            reps=data["reps"],
            duration_seconds=data.get("duration_seconds")
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return workout_exercise_schema.dump(workout_exercise), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)