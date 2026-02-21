from flask import Blueprint, request, render_template, jsonify
from app.services.gemini_service import create_study_plan

planner_bp = Blueprint('planner', __name__)

@planner_bp.route('/planner', methods=['GET', 'POST'])
def planner():
    if request.method == 'POST':
        topic = request.form.get('topic')
        hours = request.form.get('hours')
        difficulty = request.form.get('difficulty')
        
        if not topic or not hours:
            return render_template('planner.html', error="Please provide all required fields.")
            
        plan = create_study_plan(topic, hours, difficulty)
        return render_template('planner_result.html', plan=plan)
    
    return render_template('planner.html')
