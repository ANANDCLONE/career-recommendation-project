"""
Careers Routes: /careers, /select-career
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from db import get_db_connection, rows_to_dicts
import json

careers_bp = Blueprint('careers', __name__)


@careers_bp.route('/careers', methods=['GET'])
def get_careers():
    stream = request.args.get('stream')
    try:
        conn = get_db_connection()
        if stream:
            careers = rows_to_dicts(conn.execute(
                "SELECT * FROM careers WHERE stream = ? OR stream = 'Any'",
                (stream,)
            ).fetchall())
        else:
            careers = rows_to_dicts(conn.execute('SELECT * FROM careers').fetchall())
        for c in careers:
            if isinstance(c.get('required_skills'), str):
                c['required_skills'] = json.loads(c['required_skills'])
        return jsonify({'careers': careers})
    except Exception as e:
        if 'FOREIGN KEY constraint failed' in str(e):
            return jsonify({'error': 'Session expired or user not found. Please log out and register/login again.'}), 401
        return jsonify({'error': str(e)}), 500


@careers_bp.route('/select-career', methods=['POST'])
@jwt_required()
def select_career():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    career_id = data.get('career_id')

    if not career_id:
        return jsonify({'error': 'career_id is required'}), 400

    try:
        conn = get_db_connection()
        # INSERT OR IGNORE is SQLite's equivalent of INSERT IGNORE
        conn.execute(
            'INSERT OR IGNORE INTO user_careers (user_id, career_id) VALUES (?, ?)',
            (user_id, career_id)
        )
        conn.commit()
        return jsonify({'message': 'Career selected successfully'})
    except Exception as e:
        if 'FOREIGN KEY constraint failed' in str(e):
            return jsonify({'error': 'Session expired or user not found. Please log out and register/login again.'}), 401
        return jsonify({'error': str(e)}), 500


@careers_bp.route('/my-careers', methods=['GET'])
@jwt_required()
def get_my_careers():
    user_id = int(get_jwt_identity())
    try:
        conn = get_db_connection()
        careers = rows_to_dicts(conn.execute(
            '''SELECT c.*, uc.selected_at
               FROM careers c
               JOIN user_careers uc ON c.id = uc.career_id
               WHERE uc.user_id = ?''',
            (user_id,)
        ).fetchall())
        for c in careers:
            if isinstance(c.get('required_skills'), str):
                c['required_skills'] = json.loads(c['required_skills'])
        return jsonify({'careers': careers})
    except Exception as e:
        if 'FOREIGN KEY constraint failed' in str(e):
            return jsonify({'error': 'Session expired or user not found. Please log out and register/login again.'}), 401
        return jsonify({'error': str(e)}), 500
