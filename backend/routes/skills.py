"""
Skills Routes: /skill-gap, /skill-resources
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from db import get_db_connection, rows_to_dicts
import json

skills_bp = Blueprint('skills', __name__)

# Career → Required skill names mapping
CAREER_SKILLS = {
    'Software Engineer': ['Python Programming', 'Data Structures & Algorithms', 'SQL & Databases', 'Communication Skills'],
    'Data Scientist': ['Python Programming', 'Machine Learning', 'Statistics & Probability', 'SQL & Databases'],
    'Medical Doctor': ['Research & Analysis', 'Communication Skills', 'Public Speaking'],
    'Mechanical Engineer': ['Research & Analysis', 'Communication Skills'],
    'Biotechnologist': ['Research & Analysis', 'Statistics & Probability'],
    'Chartered Accountant': ['Financial Analysis', 'Communication Skills'],
    'Investment Banker': ['Financial Analysis', 'Communication Skills', 'Public Speaking'],
    'Marketing Manager': ['Digital Marketing', 'Communication Skills', 'Creative Thinking', 'Public Speaking'],
    'Business Analyst': ['SQL & Databases', 'Financial Analysis', 'Communication Skills', 'Research & Analysis'],
    'HR Manager': ['Communication Skills', 'Leadership', 'Public Speaking'],
    'UX/UI Designer': ['UI/UX Design', 'Creative Thinking', 'Communication Skills'],
    'Journalist': ['Research & Analysis', 'Communication Skills', 'Public Speaking', 'Creative Thinking'],
    'Lawyer': ['Research & Analysis', 'Communication Skills', 'Public Speaking', 'Legal Writing'],
    'Psychologist': ['Communication Skills', 'Research & Analysis', 'Public Speaking'],
    'Content Creator': ['Creative Thinking', 'Video Editing', 'Communication Skills', 'Digital Marketing'],
}


@skills_bp.route('/skill-gap', methods=['GET'])
@jwt_required()
def get_skill_gap():
    """Returns skills needed for a career and what the user still needs to learn."""
    user_id = int(get_jwt_identity())
    career_name = request.args.get('career')

    if not career_name:
        return jsonify({'error': 'career parameter is required'}), 400

    required_skills = CAREER_SKILLS.get(career_name, [])

    try:
        conn = get_db_connection()
        if required_skills:
            placeholders = ','.join(['?'] * len(required_skills))
            skill_details = rows_to_dicts(conn.execute(
                f'SELECT * FROM skills WHERE name IN ({placeholders})',
                required_skills
            ).fetchall())
        else:
            skill_details = []

        return jsonify({
            'career': career_name,
            'required_skills': skill_details,
            'skill_count': len(skill_details)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@skills_bp.route('/skill-resources', methods=['GET'])
def get_skill_resources():
    """Returns learning resources for a specific skill."""
    skill_name = request.args.get('skill')
    skill_id = request.args.get('skill_id')

    try:
        conn = get_db_connection()
        if skill_id:
            resources = rows_to_dicts(conn.execute(
                '''SELECT sr.*, s.name as skill_name
                   FROM skill_resources sr
                   JOIN skills s ON sr.skill_id = s.id
                   WHERE sr.skill_id = ?''',
                (skill_id,)
            ).fetchall())
        elif skill_name:
            resources = rows_to_dicts(conn.execute(
                '''SELECT sr.*, s.name as skill_name
                   FROM skill_resources sr
                   JOIN skills s ON sr.skill_id = s.id
                   WHERE s.name LIKE ?''',
                (f'%{skill_name}%',)
            ).fetchall())
        else:
            return jsonify({'error': 'skill or skill_id required'}), 400
        return jsonify({'resources': resources})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@skills_bp.route('/all-skills', methods=['GET'])
def get_all_skills():
    try:
        conn = get_db_connection()
        skills = rows_to_dicts(conn.execute('SELECT * FROM skills ORDER BY category, name').fetchall())
        return jsonify({'skills': skills})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
