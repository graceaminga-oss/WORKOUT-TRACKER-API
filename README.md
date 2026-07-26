# Workout Tracker API

## Project Description

Workout Tracker API is a RESTful backend application built using Flask, SQLAlchemy, Marshmallow, and SQLite. The application allows users to create workouts, create exercises, and associate multiple exercises with workouts. Each relationship between a workout and an exercise stores additional information such as the number of sets, repetitions, and duration.

This project was developed as part of the Flask SQLAlchemy Summative Lab to demonstrate:

* Flask application development
* SQLAlchemy models and relationships
* Database migrations with Flask-Migrate
* Marshmallow serialization and validation
* RESTful API development
* Model, schema, and database validations

---

# Technologies Used

* Python
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite
* Pipenv
* Git

---

# Project Setup

### 1. Create a project folder

mkdir workout-tracker-api

### 2. Move into the project folder

cd workout-tracker-api

### 3. Create a virtual environment using Pipenv

 Install Pipenv
pip install pipenv

### 4. Activate the virtual environment

pipenv shell

Alternatively, every command in this project can be run using `pipenv run`, which is the approach used throughout this project.

### 5. Install the required packages


pipenv install flask
pipenv install flask-sqlalchemy
pipenv install flask-migrate
pipenv install marshmallow


Additional packages used during development:

pipenv install ipdb

### 6. Create the project structure

workout-tracker-api/
│
├── server/
│   ├── app.py
│   ├── config.py
│   ├── models.py
│   ├── schemas.py
│   ├── seed.py
│   └── __init__.py
│
├── migrations/
├── instance/
├── Pipfile
├── Pipfile.lock
├── README.md
└── .gitignore

# Database Setup

Initialize the migrations folder.

pipenv run flask --app server.app db init


Create a migration.

pipenv run flask --app server.app db migrate -m "Create workout tables"


If the models are updated later, create another migration.

pipenv run flask --app server.app db migrate -m "Update workout models"


Apply all migrations to the database.

pipenv run flask --app server.app db upgrade


# Seed the Database

Populate the database with sample data.

pipenv run python -m server.seed


The seed file:

* Clears existing records.
* Creates sample exercises.
* Creates sample workouts.
* Links exercises to workouts through the `WorkoutExercise` join table.


# Running the Application

Start the Flask development server.

pipenv run python -m server.app


The API runs at:

http://127.0.0.1:5000


# API Endpoints

## Home

| Method | Endpoint | Description                    |
| ------ | -------- | ------------------------------ |
| GET    | `/`      | Verify that the API is running |

## Exercises

| Method | Endpoint          | Description                                       |
| ------ | ----------------- | ------------------------------------------------- |
| GET    | `/exercises`      | Retrieve all exercises                            |
| GET    | `/exercises/<id>` | Retrieve one exercise and its associated workouts |
| POST   | `/exercises`      | Create a new exercise                             |
| DELETE | `/exercises/<id>` | Delete an exercise                                |

## Workouts

| Method | Endpoint         | Description                                       |
| ------ | ---------------- | ------------------------------------------------- |
| GET    | `/workouts`      | Retrieve all workouts                             |
| GET    | `/workouts/<id>` | Retrieve one workout and its associated exercises |
| POST   | `/workouts`      | Create a new workout                              |
| DELETE | `/workouts/<id>` | Delete a workout                                  |

## Workout Exercises

| Method | Endpoint                                                           | Description                                                         |
| ------ | ------------------------------------------------------------------ | ------------------------------------------------------------------- |
| POST   | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout together with sets, reps, and duration |

---

# Features

* Create workouts
* View workouts
* Delete workouts
* Create exercises
* View exercises
* Delete exercises
* Associate exercises with workouts
* SQLAlchemy model relationships
* Database migrations using Flask-Migrate
* Marshmallow serialization and deserialization
* Table constraints
* Model validations
* Schema validations
* Database seeding with sample data

---

# Validation Rules

The application includes validation at multiple levels:

### Database Constraints

* Required fields cannot be null.
* Primary keys are automatically generated.
* Foreign keys enforce valid relationships.

### Model Validations

Examples include:

* Exercise names must contain at least two characters.
* Workout duration must be greater than zero.
* Sets and reps must be greater than zero.

### Schema Validations

Examples include:

* Exercise category must be one of:

  * Strength
  * Cardio
  * Flexibility
  * Balance
* Workout notes cannot exceed the maximum allowed length.

---

# Testing the API

The endpoints tested using:

* Thunder Client
