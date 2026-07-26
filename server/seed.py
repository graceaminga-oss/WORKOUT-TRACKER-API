from datetime import date

from server.app import app
from server.config import db
from server.models import Exercise, Workout, WorkoutExercise

with app.app_context():
    print("Deleting existing data...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    db.session.commit()

    print("Creating exercises...")

    push_up = Exercise(
        name="Push-up",
        category="Strength",
        equipment_needed=False
    )

    squat = Exercise(
        name="Squat",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    plank = Exercise(
        name="Plank",
        category="Strength",
        equipment_needed=False
    )

    db.session.add_all([
        push_up,
        squat,
        running,
        plank
    ])

    print("Creating workouts...")

    workout1 = Workout(
        date=date(2026, 7, 26),
        duration_minutes=45,
        notes="Upper body workout"
    )

    workout2 = Workout(
        date=date(2026, 7, 27),
        duration_minutes=30,
        notes="Morning cardio"
    )

    db.session.add_all([
        workout1,
        workout2
    ])

    db.session.commit()

    print("Linking workouts and exercises...")

    workout_exercise1 = WorkoutExercise(
        workout=workout1,
        exercise=push_up,
        sets=3,
        reps=15,
        duration_seconds=None
    )

    workout_exercise2 = WorkoutExercise(
        workout=workout1,
        exercise=squat,
        sets=3,
        reps=12,
        duration_seconds=None
    )

    workout_exercise3 = WorkoutExercise(
        workout=workout2,
        exercise=running,
        sets=1,
        reps=1,
        duration_seconds=1800
    )

    workout_exercise4 = WorkoutExercise(
        workout=workout2,
        exercise=plank,
        sets=3,
        reps=1,
        duration_seconds=60
    )

    db.session.add_all([
        workout_exercise1,
        workout_exercise2,
        workout_exercise3,
        workout_exercise4
    ])

    db.session.commit()

    print("Database seeded successfully!")
   