from flask import Blueprint, request, render_template, jsonify
from app.services.gemini_service import model

chatbot_bp = Blueprint('chatbot', __name__)

@chatbot_bp.route('/chat', methods=['GET', 'POST'])
def chat():
    if request.method == 'POST':
        if request.is_json:
            user_input = request.json.get('message')
        else:
            user_input = request.form.get('input')

        if not user_input:
            return jsonify({'error': 'No input provided'}), 400
        
        try:
            if model:
                chat = model.start_chat(history=[])
                response = chat.send_message(user_input)
                bot_response = response.text
            else:
                bot_response = "I'm sorry, I cannot chat right now. Please configure my API key."
        except Exception as e:
            bot_response = f"An error occurred: {str(e)}"
            
        if request.is_json:
            return jsonify({'reply': bot_response})
        else:
            return jsonify({'response': bot_response})
    
    return render_template('chatbot.html')
