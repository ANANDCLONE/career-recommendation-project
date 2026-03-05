"""
Aptitude Questions Routes: /aptitude-questions, /submit-test
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from db import get_db_connection, dict_from_row, rows_to_dicts
import json

questions_bp = Blueprint('questions', __name__)


@questions_bp.route('/aptitude-questions', methods=['GET'])
@jwt_required()
def get_questions():
    user_id = int(get_jwt_identity())
    stream = request.args.get('stream')
    year = request.args.get('year')

    try:
        conn = get_db_connection()

        if not stream or not year:
            user = dict_from_row(conn.execute('SELECT stream, year FROM users WHERE id = ?', (user_id,)).fetchone())
            if user:
                stream = stream or user['stream']
                year = year or user['year']

        if not stream or not year:
            return jsonify({'error': 'Stream and year are required'}), 400

        questions = rows_to_dicts(conn.execute(
            '''SELECT id, question, option_a, option_b, option_c, option_d, category, difficulty
               FROM aptitude_questions
               WHERE stream = ? AND year = ?
               ORDER BY RANDOM() LIMIT 10''',
            (stream, year)
        ).fetchall())

        return jsonify({'questions': questions, 'total': len(questions), 'stream': stream, 'year': year})

    except Exception as e:
        if 'FOREIGN KEY constraint failed' in str(e):
            return jsonify({'error': 'Session expired or user not found. Please log out and register/login again.'}), 401
        return jsonify({'error': str(e)}), 500


@questions_bp.route('/submit-test', methods=['POST'])
@jwt_required()
def submit_test():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    answers = data.get('answers', {})

    if not answers:
        return jsonify({'error': 'No answers provided'}), 400

    try:
        conn = get_db_connection()
        question_ids = list(answers.keys())
        placeholders = ','.join(['?'] * len(question_ids))
        questions = rows_to_dicts(conn.execute(
            f'SELECT id, correct_option, category FROM aptitude_questions WHERE id IN ({placeholders})',
            question_ids
        ).fetchall())

        total_score = 0
        max_score = len(questions)
        category_scores = {}

        for q in questions:
            q_id = str(q['id'])
            category = q['category']
            if category not in category_scores:
                category_scores[category] = {'correct': 0, 'total': 0}
            category_scores[category]['total'] += 1

            if answers.get(q_id, '').upper() == q['correct_option']:
                total_score += 1
                category_scores[category]['correct'] += 1

        percentage = round((total_score / max_score) * 100, 2) if max_score > 0 else 0

        cursor = conn.execute(
            '''INSERT INTO test_results (user_id, total_score, max_score, percentage, category_scores)
               VALUES (?, ?, ?, ?, ?)''',
            (user_id, total_score, max_score, percentage, json.dumps(category_scores))
        )
        result_id = cursor.lastrowid
        conn.commit()

        return jsonify({
            'result_id': result_id,
            'total_score': total_score,
            'max_score': max_score,
            'percentage': percentage,
            'category_scores': category_scores,
            'message': f'Test submitted! You scored {total_score}/{max_score} ({percentage}%)'
        })

    except Exception as e:
        if 'FOREIGN KEY constraint failed' in str(e):
            return jsonify({'error': 'Session expired or user not found. Please log out and register/login again.'}), 401
        return jsonify({'error': str(e)}), 500


@questions_bp.route('/test-history', methods=['GET'])
@jwt_required()
def get_test_history():
    user_id = int(get_jwt_identity())
    try:
        conn = get_db_connection()
        results = rows_to_dicts(conn.execute(
            '''SELECT id, total_score, max_score, percentage, category_scores, taken_at
               FROM test_results WHERE user_id = ? ORDER BY taken_at DESC LIMIT 5''',
            (user_id,)
        ).fetchall())
        for r in results:
            if isinstance(r['category_scores'], str):
                r['category_scores'] = json.loads(r['category_scores'])
        return jsonify({'history': results})
    except Exception as e:
        if 'FOREIGN KEY constraint failed' in str(e):
            return jsonify({'error': 'Session expired or user not found. Please log out and register/login again.'}), 401
        return jsonify({'error': str(e)}), 500
