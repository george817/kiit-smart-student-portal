import os
import google.generativeai as genai

# Configure Gemini API
# MOCK API KEY - User should replace this with their actual key or set in environment variables
GENAI_API_KEY = os.environ.get("GEMINI_API_KEY")

if GENAI_API_KEY:
    genai.configure(api_key=GENAI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
else:
    model = None
    print("Warning: GEMINI_API_KEY not found in environment variables. Gemini features will likely fail.")

def generate_response(prompt):
    """
    Generates a response from the Gemini API.
    """
    if not model:
        return "Error: Gemini API key not configured."
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"

def analyze_resume_text(resume_text):
    """
    Analyzes resume text using Gemini.
    """
    prompt = f"""
    Please analyze the following resume text and provide:
    1. A summary of the candidate's profile.
    2. Key strengths.
    3. Areas for improvement.
    4. Suggested job roles.

    Resume Text:
    {resume_text}
    """
    return generate_response(prompt)

def create_study_plan(topic, hours_per_week, difficulty):
    """
    Generates a study plan using Gemini.
    """
    prompt = f"""
    Create a detailed study plan for learning {topic}.
    Constraints:
    - Time available: {hours_per_week} hours per week.
    - Difficulty level: {difficulty}.
    
    Include:
    - Weekly breakdown of topics.
    - Recommended resources (books, websites).
    - Practice exercises.
    """
    return generate_response(prompt)
