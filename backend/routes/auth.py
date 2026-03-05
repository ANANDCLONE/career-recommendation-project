"""
Authentication Routes: /register, /login, /profile
"""
from flask import Blueprint, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from db import get_db_connection, dict_from_row

auth_bp = Blueprint('auth', __name__)
bcrypt = Bcrypt()


@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name', '').strip()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')
    stream = data.get('stream')
    year = data.get('year')

    if not all([name, email, password]):
        return jsonify({'error': 'Name, email and password are required'}), 400

    if len(password) < 6:
        return jsonify({'error': 'Password must be at least 6 characters'}), 400

    password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    try:
        conn = get_db_connection()
        # Check if email already exists
        existing = conn.execute('SELECT id FROM users WHERE email = ?', (email,)).fetchone()
        if existing:
            return jsonify({'error': 'Email already registered'}), 409

        cursor = conn.execute(
            'INSERT INTO users (name, email, password_hash, stream, year) VALUES (?, ?, ?, ?, ?)',
            (name, email, password_hash, stream, year)
        )
        user_id = cursor.lastrowid
        conn.commit()

        token = create_access_token(identity=str(user_id))
        return jsonify({
            'message': 'Registration successful!',
            'token': token,
            'user': {'id': user_id, 'name': name, 'email': email, 'stream': stream, 'year': year}
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')

    if not email or not password:
        return jsonify({'error': 'Email and password required'}), 400

    try:
        conn = get_db_connection()
        user = dict_from_row(conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone())

        if not user or not bcrypt.check_password_hash(user['password_hash'], password):
            return jsonify({'error': 'Invalid email or password'}), 401

        token = create_access_token(identity=str(user['id']))
        return jsonify({
            'message': 'Login successful!',
            'token': token,
            'user': {
                'id': user['id'],
                'name': user['name'],
                'email': user['email'],
                'stream': user['stream'],
                'year': user['year']
            }
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    user_id = int(get_jwt_identity())
    try:
        conn = get_db_connection()
        user = dict_from_row(conn.execute(
            'SELECT id, name, email, stream, year, created_at FROM users WHERE id = ?',
            (user_id,)
        ).fetchone())
        if not user:
            return jsonify({'error': 'User not found'}), 404
        return jsonify({'user': user})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    stream = data.get('stream')
    year = data.get('year')

    try:
        conn = get_db_connection()
        conn.execute(
            'UPDATE users SET stream = ?, year = ? WHERE id = ?',
            (stream, year, user_id)
        )
        conn.commit()
        return jsonify({'message': 'Profile updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
