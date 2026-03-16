"""
Prep-Predict: AI-Powered College & Career Intelligence Platform
Flask Backend - Main Application Entry Point
"""

from flask import Flask, render_template, request, jsonify, session
import os
import json
import random
from predictor import CollegePredictor
from app.services.ai_service import AIAdvisorService
from app.services.analytics_service import AnalyticsService

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'prep-predict-secret-2024')

# Initialize services
predictor = CollegePredictor()
ai_service = AIAdvisorService()
analytics_service = AnalyticsService()

# ─────────────────────────────────────────────
# PAGE ROUTES
# ─────────────────────────────────────────────

@app.route('/')
def landing():
    return render_template('landing.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/predictor')
def predictor_page():
    return render_template('predictor.html')

@app.route('/explorer')
def college_explorer():
    return render_template('explorer.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/career')
def career_intelligence():
    return render_template('career.html')

@app.route('/advisor')
def ai_advisor():
    return render_template('advisor.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

# ─────────────────────────────────────────────
# API ROUTES - PREDICTION ENGINE
# ─────────────────────────────────────────────

@app.route('/api/predict', methods=['POST'])
def predict():
    """Core KCET prediction engine - preserves original logic"""
    try:
        data = request.get_json()
        rank = int(data.get('rank', 0))
        category = data.get('category', 'GM')
        preferred_branch = data.get('branch', '')
        preferred_location = data.get('location', '')

        results = predictor.predict_colleges(rank, category, preferred_branch, preferred_location)

        # Enhanced response with probability analysis
        enhanced_results = []
        for college in results:
            prob = predictor.calculate_probability(rank, college, category)
            enhanced_results.append({
                **college,
                'probability': prob,
                'probability_label': get_probability_label(prob),
                'probability_color': get_probability_color(prob)
            })

        return jsonify({
            'success': True,
            'colleges': enhanced_results,
            'total': len(enhanced_results),
            'rank': rank,
            'category': category
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/probability-curve', methods=['POST'])
def probability_curve():
    """Generate rank vs probability curve data for charts"""
    try:
        data = request.get_json()
        college_name = data.get('college_name', '')
        category = data.get('category', 'GM')
        curve_data = predictor.get_probability_curve(college_name, category)
        return jsonify({'success': True, 'curve': curve_data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/colleges', methods=['GET'])
def get_colleges():
    """Get all colleges with optional filters"""
    try:
        branch = request.args.get('branch', '')
        location = request.args.get('location', '')
        min_placement = request.args.get('min_placement', 0, type=float)
        sort_by = request.args.get('sort_by', 'rank')

        colleges = predictor.get_all_colleges(branch, location, min_placement, sort_by)
        return jsonify({'success': True, 'colleges': colleges})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/branches', methods=['GET'])
def get_branches():
    """Get all available branches"""
    branches = predictor.get_branches()
    return jsonify({'success': True, 'branches': branches})


@app.route('/api/locations', methods=['GET'])
def get_locations():
    """Get all available locations"""
    locations = predictor.get_locations()
    return jsonify({'success': True, 'locations': locations})


# ─────────────────────────────────────────────
# API ROUTES - AI SERVICES
# ─────────────────────────────────────────────

@app.route('/api/career-roadmap', methods=['POST'])
def career_roadmap():
    """AI-powered career roadmap generation"""
    try:
        data = request.get_json()
        branch = data.get('branch', 'Computer Science')
        interests = data.get('interests', [])
        college_tier = data.get('college_tier', 'tier2')

        roadmap = ai_service.generate_career_roadmap(branch, interests, college_tier)
        return jsonify({'success': True, 'roadmap': roadmap})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/chat', methods=['POST'])
def ai_chat():
    """AI advisor chat endpoint"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        history = data.get('history', [])
        context = data.get('context', {})

        response = ai_service.chat(message, history, context)
        return jsonify({'success': True, 'response': response})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/skill-analysis', methods=['POST'])
def skill_analysis():
    """Skill gap analysis for a given branch/career"""
    try:
        data = request.get_json()
        branch = data.get('branch', '')
        target_role = data.get('target_role', '')
        current_skills = data.get('current_skills', [])

        analysis = ai_service.analyze_skill_gap(branch, target_role, current_skills)
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/salary-prediction', methods=['POST'])
def salary_prediction():
    """Future salary prediction based on branch and college tier"""
    try:
        data = request.get_json()
        branch = data.get('branch', '')
        college_tier = data.get('college_tier', 'tier2')
        years_exp = data.get('years', 5)

        prediction = analytics_service.predict_salary(branch, college_tier, years_exp)
        return jsonify({'success': True, 'prediction': prediction})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ─────────────────────────────────────────────
# API ROUTES - ANALYTICS
# ─────────────────────────────────────────────

@app.route('/api/analytics/overview', methods=['GET'])
def analytics_overview():
    """Platform-wide analytics overview"""
    data = analytics_service.get_overview()
    return jsonify({'success': True, 'data': data})


@app.route('/api/analytics/branch-demand', methods=['GET'])
def branch_demand():
    """Branch demand and market trends"""
    data = analytics_service.get_branch_demand()
    return jsonify({'success': True, 'data': data})


@app.route('/api/analytics/placement-insights', methods=['GET'])
def placement_insights():
    """Placement statistics and insights"""
    data = analytics_service.get_placement_insights()
    return jsonify({'success': True, 'data': data})


@app.route('/api/analytics/admission-heatmap', methods=['POST'])
def admission_heatmap():
    """Admission probability heatmap data"""
    try:
        data = request.get_json()
        category = data.get('category', 'GM')
        heatmap = analytics_service.get_admission_heatmap(category, predictor)
        return jsonify({'success': True, 'heatmap': heatmap})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ─────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────

def get_probability_label(prob):
    if prob >= 80: return 'High'
    if prob >= 50: return 'Medium'
    if prob >= 25: return 'Low'
    return 'Very Low'

def get_probability_color(prob):
    if prob >= 80: return '#00d4aa'
    if prob >= 50: return '#f59e0b'
    if prob >= 25: return '#f97316'
    return '#ef4444'


if __name__ == '__main__':
    app.run(debug=True, port=5000)
