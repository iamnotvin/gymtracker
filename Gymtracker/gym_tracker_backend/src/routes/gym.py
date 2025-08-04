from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from src.models.user import User, db
from src.models.gym import Gym, Membership
from datetime import datetime, timedelta

gym_bp = Blueprint('gym', __name__)

@gym_bp.route('/gyms', methods=['GET'])
@jwt_required()
def get_gyms():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # If user is gym owner, return their gyms
        if user.role == 'gym_owner':
            gyms = Gym.query.filter_by(owner_id=current_user_id).all()
        else:
            # For members, return gyms they have memberships with
            memberships = Membership.query.filter_by(user_id=current_user_id).all()
            gym_ids = [m.gym_id for m in memberships]
            gyms = Gym.query.filter(Gym.id.in_(gym_ids)).all() if gym_ids else []
        
        return jsonify({
            'gyms': [gym.to_dict() for gym in gyms]
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get gyms', 'details': str(e)}), 500

@gym_bp.route('/gyms', methods=['POST'])
@jwt_required()
def create_gym():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Only gym owners can create gyms
        if user.role != 'gym_owner':
            return jsonify({'error': 'Only gym owners can create gyms'}), 403
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('name'):
            return jsonify({'error': 'Gym name is required'}), 400
        
        gym = Gym(
            name=data['name'].strip(),
            description=data.get('description', '').strip(),
            address=data.get('address', '').strip(),
            phone=data.get('phone', '').strip(),
            email=data.get('email', '').strip(),
            owner_id=current_user_id
        )
        
        db.session.add(gym)
        db.session.commit()
        
        return jsonify({
            'message': 'Gym created successfully',
            'gym': gym.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create gym', 'details': str(e)}), 500

@gym_bp.route('/gyms/<int:gym_id>', methods=['GET'])
@jwt_required()
def get_gym(gym_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        gym = Gym.query.get_or_404(gym_id)
        
        # Check if user has access to this gym
        if user.role == 'gym_owner' and gym.owner_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        elif user.role == 'member':
            membership = Membership.query.filter_by(user_id=current_user_id, gym_id=gym_id).first()
            if not membership:
                return jsonify({'error': 'Access denied'}), 403
        
        return jsonify({
            'gym': gym.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get gym', 'details': str(e)}), 500

@gym_bp.route('/gyms/<int:gym_id>', methods=['PUT'])
@jwt_required()
def update_gym(gym_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        gym = Gym.query.get_or_404(gym_id)
        
        # Only gym owner can update their gym
        if user.role != 'gym_owner' or gym.owner_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        
        # Update allowed fields
        allowed_fields = ['name', 'description', 'address', 'phone', 'email']
        for field in allowed_fields:
            if field in data:
                setattr(gym, field, data[field])
        
        gym.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Gym updated successfully',
            'gym': gym.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to update gym', 'details': str(e)}), 500

@gym_bp.route('/gyms/<int:gym_id>/members', methods=['GET'])
@jwt_required()
def get_gym_members(gym_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        gym = Gym.query.get_or_404(gym_id)
        
        # Only gym owner can view members
        if user.role != 'gym_owner' or gym.owner_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        memberships = Membership.query.filter_by(gym_id=gym_id).all()
        
        members_data = []
        for membership in memberships:
            member_info = membership.to_dict()
            member_info['user'] = membership.user.to_dict()
            members_data.append(member_info)
        
        return jsonify({
            'members': members_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get gym members', 'details': str(e)}), 500

@gym_bp.route('/gyms/<int:gym_id>/memberships', methods=['POST'])
@jwt_required()
def create_membership():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        gym_id = data.get('gym_id')
        
        if not gym_id:
            return jsonify({'error': 'Gym ID is required'}), 400
        
        gym = Gym.query.get_or_404(gym_id)
        
        # Check if membership already exists
        existing_membership = Membership.query.filter_by(
            user_id=current_user_id, 
            gym_id=gym_id
        ).first()
        
        if existing_membership:
            return jsonify({'error': 'Membership already exists'}), 400
        
        # Create new membership
        membership = Membership(
            user_id=current_user_id,
            gym_id=gym_id,
            membership_type=data.get('membership_type', 'basic'),
            monthly_fee=data.get('monthly_fee', 0.0),
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow() + timedelta(days=30)  # Default 1 month
        )
        
        db.session.add(membership)
        db.session.commit()
        
        return jsonify({
            'message': 'Membership created successfully',
            'membership': membership.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create membership', 'details': str(e)}), 500

@gym_bp.route('/memberships', methods=['GET'])
@jwt_required()
def get_user_memberships():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        memberships = Membership.query.filter_by(user_id=current_user_id).all()
        
        memberships_data = []
        for membership in memberships:
            membership_info = membership.to_dict()
            membership_info['gym'] = membership.gym.to_dict()
            memberships_data.append(membership_info)
        
        return jsonify({
            'memberships': memberships_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get memberships', 'details': str(e)}), 500

@gym_bp.route('/memberships/<int:membership_id>', methods=['PUT'])
@jwt_required()
def update_membership(membership_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        membership = Membership.query.get_or_404(membership_id)
        
        # Check access rights
        if user.role == 'member' and membership.user_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        elif user.role == 'gym_owner' and membership.gym.owner_id != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        
        # Update allowed fields
        allowed_fields = ['membership_type', 'status', 'monthly_fee', 'end_date']
        for field in allowed_fields:
            if field in data:
                if field == 'end_date' and data[field]:
                    membership.end_date = datetime.strptime(data[field], '%Y-%m-%d')
                else:
                    setattr(membership, field, data[field])
        
        membership.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Membership updated successfully',
            'membership': membership.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to update membership', 'details': str(e)}), 500

