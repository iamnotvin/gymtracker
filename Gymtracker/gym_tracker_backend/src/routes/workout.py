from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from src.models.user import User, db
from src.models.workout import WorkoutSession, Exercise, FitnessGoal
from datetime import datetime, timedelta

workout_bp = Blueprint('workout', __name__)

@workout_bp.route('/workouts', methods=['GET'])
@jwt_required()
def get_workouts():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get query parameters for filtering
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        workout_type = request.args.get('workout_type')
        location = request.args.get('location')
        
        # Build query
        query = WorkoutSession.query.filter_by(user_id=current_user_id)
        
        if start_date:
            query = query.filter(WorkoutSession.date >= datetime.strptime(start_date, '%Y-%m-%d'))
        if end_date:
            query = query.filter(WorkoutSession.date <= datetime.strptime(end_date, '%Y-%m-%d'))
        if workout_type:
            query = query.filter_by(workout_type=workout_type)
        if location:
            query = query.filter_by(location=location)
        
        workouts = query.order_by(WorkoutSession.date.desc()).all()
        
        return jsonify({
            'workouts': [workout.to_dict() for workout in workouts]
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get workouts', 'details': str(e)}), 500

@workout_bp.route('/workouts', methods=['POST'])
@jwt_required()
def create_workout():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('name'):
            return jsonify({'error': 'Workout name is required'}), 400
        
        # Create workout session
        workout = WorkoutSession(
            user_id=current_user_id,
            gym_id=data.get('gym_id'),
            name=data['name'].strip(),
            workout_type=data.get('workout_type', 'mixed'),
            location=data.get('location', 'gym'),
            duration_minutes=data.get('duration_minutes'),
            calories_burned=data.get('calories_burned'),
            notes=data.get('notes', '').strip(),
            date=datetime.strptime(data['date'], '%Y-%m-%d %H:%M:%S') if data.get('date') else datetime.utcnow()
        )
        
        db.session.add(workout)
        db.session.flush()  # Get the workout ID
        
        # Add exercises if provided
        exercises_data = data.get('exercises', [])
        for exercise_data in exercises_data:
            exercise = Exercise(
                workout_session_id=workout.id,
                name=exercise_data['name'].strip(),
                category=exercise_data.get('category'),
                sets=exercise_data.get('sets'),
                reps=exercise_data.get('reps'),
                weight=exercise_data.get('weight'),
                distance=exercise_data.get('distance'),
                duration_seconds=exercise_data.get('duration_seconds'),
                rest_seconds=exercise_data.get('rest_seconds'),
                notes=exercise_data.get('notes', '').strip()
            )
            db.session.add(exercise)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Workout created successfully',
            'workout': workout.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create workout', 'details': str(e)}), 500

@workout_bp.route('/workouts/<int:workout_id>', methods=['GET'])
@jwt_required()
def get_workout(workout_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        workout = WorkoutSession.query.get_or_404(workout_id)
        
        # Check if user owns this workout
        if workout.user_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        return jsonify({
            'workout': workout.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get workout', 'details': str(e)}), 500

@workout_bp.route('/workouts/<int:workout_id>', methods=['PUT'])
@jwt_required()
def update_workout(workout_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        workout = WorkoutSession.query.get_or_404(workout_id)
        
        # Check if user owns this workout
        if workout.user_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        
        # Update allowed fields
        allowed_fields = [
            'name', 'workout_type', 'location', 'duration_minutes',
            'calories_burned', 'notes', 'date'
        ]
        
        for field in allowed_fields:
            if field in data:
                if field == 'date' and data[field]:
                    workout.date = datetime.strptime(data[field], '%Y-%m-%d %H:%M:%S')
                else:
                    setattr(workout, field, data[field])
        
        db.session.commit()
        
        return jsonify({
            'message': 'Workout updated successfully',
            'workout': workout.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to update workout', 'details': str(e)}), 500

@workout_bp.route('/workouts/<int:workout_id>', methods=['DELETE'])
@jwt_required()
def delete_workout(workout_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        workout = WorkoutSession.query.get_or_404(workout_id)
        
        # Check if user owns this workout
        if workout.user_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        db.session.delete(workout)
        db.session.commit()
        
        return jsonify({
            'message': 'Workout deleted successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to delete workout', 'details': str(e)}), 500

@workout_bp.route('/exercises/<int:exercise_id>', methods=['PUT'])
@jwt_required()
def update_exercise(exercise_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        exercise = Exercise.query.get_or_404(exercise_id)
        
        # Check if user owns this exercise through workout
        if exercise.workout_session.user_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        
        # Update allowed fields
        allowed_fields = [
            'name', 'category', 'sets', 'reps', 'weight',
            'distance', 'duration_seconds', 'rest_seconds', 'notes'
        ]
        
        for field in allowed_fields:
            if field in data:
                setattr(exercise, field, data[field])
        
        db.session.commit()
        
        return jsonify({
            'message': 'Exercise updated successfully',
            'exercise': exercise.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to update exercise', 'details': str(e)}), 500

@workout_bp.route('/goals', methods=['GET'])
@jwt_required()
def get_fitness_goals():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        goals = FitnessGoal.query.filter_by(user_id=current_user_id).order_by(FitnessGoal.created_at.desc()).all()
        
        return jsonify({
            'goals': [goal.to_dict() for goal in goals]
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get fitness goals', 'details': str(e)}), 500

@workout_bp.route('/goals', methods=['POST'])
@jwt_required()
def create_fitness_goal():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('goal_type'):
            return jsonify({'error': 'Goal type is required'}), 400
        
        goal = FitnessGoal(
            user_id=current_user_id,
            goal_type=data['goal_type'],
            target_value=data.get('target_value'),
            current_value=data.get('current_value', 0),
            target_date=datetime.strptime(data['target_date'], '%Y-%m-%d') if data.get('target_date') else None,
            description=data.get('description', '').strip()
        )
        
        db.session.add(goal)
        db.session.commit()
        
        return jsonify({
            'message': 'Fitness goal created successfully',
            'goal': goal.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create fitness goal', 'details': str(e)}), 500

@workout_bp.route('/goals/<int:goal_id>', methods=['PUT'])
@jwt_required()
def update_fitness_goal(goal_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        goal = FitnessGoal.query.get_or_404(goal_id)
        
        # Check if user owns this goal
        if goal.user_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        
        # Update allowed fields
        allowed_fields = [
            'goal_type', 'target_value', 'current_value',
            'target_date', 'status', 'description'
        ]
        
        for field in allowed_fields:
            if field in data:
                if field == 'target_date' and data[field]:
                    goal.target_date = datetime.strptime(data[field], '%Y-%m-%d')
                else:
                    setattr(goal, field, data[field])
        
        goal.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Fitness goal updated successfully',
            'goal': goal.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to update fitness goal', 'details': str(e)}), 500

@workout_bp.route('/stats', methods=['GET'])
@jwt_required()
def get_workout_stats():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get date range for stats (default to last 30 days)
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=30)
        
        if request.args.get('start_date'):
            start_date = datetime.strptime(request.args.get('start_date'), '%Y-%m-%d')
        if request.args.get('end_date'):
            end_date = datetime.strptime(request.args.get('end_date'), '%Y-%m-%d')
        
        # Get workout statistics
        workouts = WorkoutSession.query.filter(
            WorkoutSession.user_id == current_user_id,
            WorkoutSession.date >= start_date,
            WorkoutSession.date <= end_date
        ).all()
        
        total_workouts = len(workouts)
        total_duration = sum(w.duration_minutes or 0 for w in workouts)
        total_calories = sum(w.calories_burned or 0 for w in workouts)
        
        # Workout type breakdown
        workout_types = {}
        for workout in workouts:
            workout_type = workout.workout_type or 'unknown'
            workout_types[workout_type] = workout_types.get(workout_type, 0) + 1
        
        # Location breakdown
        locations = {}
        for workout in workouts:
            location = workout.location or 'unknown'
            locations[location] = locations.get(location, 0) + 1
        
        return jsonify({
            'stats': {
                'total_workouts': total_workouts,
                'total_duration_minutes': total_duration,
                'total_calories_burned': total_calories,
                'average_duration': total_duration / total_workouts if total_workouts > 0 else 0,
                'average_calories': total_calories / total_workouts if total_workouts > 0 else 0,
                'workout_types': workout_types,
                'locations': locations,
                'period': {
                    'start_date': start_date.isoformat(),
                    'end_date': end_date.isoformat()
                }
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get workout stats', 'details': str(e)}), 500

