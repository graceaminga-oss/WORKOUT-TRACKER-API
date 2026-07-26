from marshmallow import validates, ValidationError, fields  # type: ignore[import]
from server.config import ma
from server.models import Exercise, Workout, WorkoutExercise

class ExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        load_instance = True

    workouts = fields.Method("get_workouts")

    def get_workouts(self, obj):
        return [
            {
                "id": we.workout.id,
                "date": we.workout.date.isoformat()
            }
            for we in obj.workout_exercises
        ]

    @validates("name")
    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise ValidationError("Exercise name must be at least 2 characters.")

    @validates("category")
    def validate_category(self, value):
        if value not in ["Strength", "Cardio", "Flexibility", "Balance"]:
            raise ValidationError(
                "Category must be Strength, Cardio, Flexibility, or Balance."
            )
        
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)


class WorkoutSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        load_instance = True

    exercises = fields.Method("get_exercises")

    def get_exercises(self, obj):
        return [
            {
                "id": we.exercise.id,
                "name": we.exercise.name,
                "category": we.exercise.category,
                "sets": we.sets,
                "reps": we.reps,
                "duration_seconds": we.duration_seconds
            }
            for we in obj.workout_exercises
        ]

    @validates("duration_minutes")
    def validate_duration(self, value):
        if value <= 0:
            raise ValidationError("Duration must be greater than 0.")

    @validates("notes")
    def validate_notes(self, value):
        if value and len(value) > 300:
            raise ValidationError("Notes cannot exceed 300 characters.")

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)        

class WorkoutExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercise
        load_instance = True

    @validates("sets")
    def validate_sets(self, value):
        if value <= 0:
            raise ValidationError("Sets must be greater than 0.")

    @validates("reps")
    def validate_reps(self, value):
        if value <= 0:
            raise ValidationError("Reps must be greater than 0.")


workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)