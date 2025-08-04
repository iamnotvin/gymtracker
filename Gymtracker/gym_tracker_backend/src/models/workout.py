from src.models.user import db
from datetime import datetime

class WorkoutSession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    gym_id = db.Column(db.Integer, db.ForeignKey('gym.id'))
    name = db.Column(db.String(100), nullable=False)
    workout_type = db.Column(db.String(50))  # strength, cardio, flexibility, mixed
    location = db.Column(db.String(20), default='gym')  # gym, home
    duration_minutes = db.Column(db.Integer)
    calories_burned = db.Column(db.Integer)
    notes = db.Column(db.Text)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='workout_sessions')
    exercises = db.relationship('Exercise', backref='workout_session', lazy=True)

    def __repr__(self):
        return f'<WorkoutSession {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'gym_id': self.gym_id,
            'name': self.name,
            'workout_type': self.workout_type,
            'location': self.location,
            'duration_minutes': self.duration_minutes,
            'calories_burned': self.calories_burned,
            'notes': self.notes,
            'date': self.date.isoformat() if self.date else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'exercises': [exercise.to_dict() for exercise in self.exercises]
        }

class Exercise(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    workout_session_id = db.Column(db.Integer, db.ForeignKey('workout_session.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50))  # chest, back, legs, arms, cardio, etc.
    sets = db.Column(db.Integer)
    reps = db.Column(db.Integer)
    weight = db.Column(db.Float)  # in kg
    distance = db.Column(db.Float)  # in km for cardio
    duration_seconds = db.Column(db.Integer)
    rest_seconds = db.Column(db.Integer)
    notes = db.Column(db.Text)

    def __repr__(self):
        return f'<Exercise {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'workout_session_id': self.workout_session_id,
            'name': self.name,
            'category': self.category,
            'sets': self.sets,
            'reps': self.reps,
            'weight': self.weight,
            'distance': self.distance,
            'duration_seconds': self.duration_seconds,
            'rest_seconds': self.rest_seconds,
            'notes': self.notes
        }

class FitnessGoal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    goal_type = db.Column(db.String(50), nullable=False)  # weight_loss, muscle_gain, endurance, strength
    target_value = db.Column(db.Float)  # target weight, muscle mass, etc.
    current_value = db.Column(db.Float)
    target_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='active')  # active, completed, paused
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='fitness_goals')

    def __repr__(self):
        return f'<FitnessGoal {self.goal_type}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'goal_type': self.goal_type,
            'target_value': self.target_value,
            'current_value': self.current_value,
            'target_date': self.target_date.isoformat() if self.target_date else None,
            'status': self.status,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

