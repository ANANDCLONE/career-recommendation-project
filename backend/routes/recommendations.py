"""
Recommendations Route: /recommendations
Scoring algorithm: matches user performance to career requirements
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from db import get_db_connection, dict_from_row, rows_to_dicts
import json

recommendations_bp = Blueprint('recommendations', __name__)

# Category → career skill mapping weights
SCORING_MAP = {
    'Physics': ['Software Engineer', 'Mechanical Engineer', 'Data Scientist'],
    'Mathematics': ['Software Engineer', 'Data Scientist', 'Chartered Accountant', 'Business Analyst'],
    'Biology': ['Medical Doctor', 'Biotechnologist'],
    'Chemistry': ['Medical Doctor', 'Biotechnologist'],
    'Computer Science': ['Software Engineer', 'Data Scientist', 'Business Analyst'],
    'Economics': ['Investment Banker', 'Business Analyst', 'Chartered Accountant'],
    'Accountancy': ['Chartered Accountant', 'Investment Banker'],
    'Business Studies': ['Marketing Manager', 'HR Manager', 'Business Analyst'],
    'History': ['Journalist', 'Lawyer'],
    'Literature': ['Journalist', 'Content Creator', 'UX/UI Designer'],
    'Political Science': ['Lawyer', 'Journalist'],
    'Psychology': ['Psychologist', 'HR Manager'],
    'Geography': ['Journalist', 'Content Creator'],
    'Fine Arts': ['UX/UI Designer', 'Content Creator'],
    'Sociology/Economics': ['Psychologist', 'Journalist', 'HR Manager'],
}


def compute_recommendations(category_scores, user_stream):
    """
    Compute career match scores based on aptitude category performance.
    Returns a sorted list of (career_name, match_score).
    """
    career_scores = {}

    for category, score_data in category_scores.items():
        if score_data['total'] == 0:
            continue
        category_pct = (score_data['correct'] / score_data['total']) * 100
        careers_in_category = SCORING_MAP.get(category, [])
        for career in careers_in_category:
            if career not in career_scores:
                career_scores[career] = {'total_weight': 0, 'count': 0}
            career_scores[career]['total_weight'] += category_pct
            career_scores[career]['count'] += 1

    results = []
    for career, data in career_scores.items():
        avg_score = data['total_weight'] / data['count']
        results.append({'career': career, 'match_score': round(avg_score, 2)})

    results.sort(key=lambda x: x['match_score'], reverse=True)
    return results[:5]  # Top 5


@recommendations_bp.route('/recommendations', methods=['GET'])
@jwt_required()
def get_recommendations():
    user_id = int(get_jwt_identity())

    try:
        conn = get_db_connection()

        # Get latest test result
        result = dict_from_row(conn.execute(
            'SELECT category_scores FROM test_results WHERE user_id = ? ORDER BY taken_at DESC LIMIT 1',
            (user_id,)
        ).fetchone())

        if not result:
            return jsonify({'error': 'Please complete the aptitude test first'}), 404

        category_scores = result['category_scores']
        if isinstance(category_scores, str):
            category_scores = json.loads(category_scores)

        # Get user stream
        user = dict_from_row(conn.execute('SELECT stream FROM users WHERE id = ?', (user_id,)).fetchone())
        user_stream = user['stream'] if user else None

        recommendations = compute_recommendations(category_scores, user_stream)

        # Fetch career details for recommendations
        career_names = [r['career'] for r in recommendations]
        if career_names:
            placeholders = ','.join(['?'] * len(career_names))
            career_rows = rows_to_dicts(conn.execute(
                f'SELECT * FROM careers WHERE name IN ({placeholders})',
                career_names
            ).fetchall())
            career_details = {c['name']: c for c in career_rows}

            for rec in recommendations:
                details = career_details.get(rec['career'], {})
                rec['career_id'] = details.get('id')
                rec['description'] = details.get('description', '')
                rec['avg_salary'] = details.get('avg_salary', '')
                rec['growth_rate'] = details.get('growth_rate', '')
                rec['icon'] = details.get('icon', 'briefcase')
                if isinstance(details.get('required_skills'), str):
                    rec['required_skills'] = json.loads(details['required_skills'])
                else:
                    rec['required_skills'] = details.get('required_skills', [])

            # Save recommendations to DB
            conn.execute('DELETE FROM recommendations WHERE user_id = ?', (user_id,))
            for rec in recommendations:
                if rec.get('career_id'):
                    conn.execute(
                        'INSERT INTO recommendations (user_id, career_id, match_score) VALUES (?, ?, ?)',
                        (user_id, rec['career_id'], rec['match_score'])
                    )
            conn.commit()
        return jsonify({'recommendations': recommendations})

    except Exception as e:
        return jsonify({'error': str(e)}), 500
