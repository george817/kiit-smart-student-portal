# KIIT Smart Student Portal

![KIIT Portal Banner](https://via.placeholder.com/800x200/800000/FFD700?text=KIIT+SMART+PORTAL)

The **KIIT Smart Student Portal** is an advanced, AI-powered web application designed specifically to empower students in their academic journey. Built on **Flask** and powered by the **Google Gemini Pro API**, it integrates generative AI seamlessly into a customized, premium UI suite featuring Maroon and Yellow styling.

---

## 🚀 Features

* **🤖 AI Chatbot (`/chat`)**: A full-page, interactive generative AI tutor. Instantly get reliable answers and detailed explanations to your complex academic questions.
* **📄 Smart Resume Analyzer (`/resume`)**: Upload your resume as a `PDF` and instantly receive a comprehensive critique from the Gemini AI covering profile summary, key strengths, improvement areas, and best-fit job roles.
* **📅 Study Planner Generator (`/planner`)**: Input your desired topic, difficulty, and available weekly hours to automatically generate a highly customized roadmap and study schedule.
* **🎨 Premium Stitch UI Integration**: A seamless, modern design optimized for clarity and aesthetic appeal, built using vanilla HTML/CSS/JS with zero bulky frontend frameworks required.

---

## 🛠 Tech Stack

* **Backend**: Python 3, Flask, Flask-SQLAlchemy
* **Frontend**: HTML5, CSS3, Vanilla JavaScript, Bootstrap 5 (for tool utility pages)
* **AI Engine**: Google Generative AI (`gemini-pro`)
* **Utilities**: PyPDF2 (Resume text extraction), python-dotenv (Environment management)
* **Database**: SQLite (SQLAlchemy ORM)

---

## ⚙️ Local Development Setup

### 1. Requirements

Ensure you have **Python 3.8+** installed on your machine.
*For MacOS, `python3` and `pip3` typically come pre-installed via Xcode tools.*

### 2. Clone the Repository

```bash
git clone https://github.com/your-username/kiitproject.git
cd kiitproject
```

### 3. Install Dependencies

Install all required Python packages using pip:
```bash
pip3 install -r requirements.txt
```

### 4. Configure Environment Variables

Create a file named `.env` in the root directory (at the same level as `run.py`).
Obtain a free [Google Gemini API Key](https://aistudio.google.com/app/apikey) and add it to the file:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

### 5. Run the Server

Start up the Flask local development server:
```bash
python3 run.py
```

Navigate to `http://127.0.0.1:5000` in your web browser to access the portal.

---

## 🗂 Project Structure

```text
kiitproject/
├── .env                  # Environment Variables (Ignored in Git)
├── .gitignore            # Git ignore rules
├── requirements.txt      # Python Dependencies list
├── run.py                # App entry point
└── app/
    ├── __init__.py       # App factory & DB config
    ├── models.py         # SQLAlchemy DB schemas
    ├── portal.db         # SQLite DB file
    ├── routes/           # Routing Blueprints (Chat, Resume, Planner)
    ├── services/         # Gemini Provider integration logic
    ├── static/           # CSS, JS, and Images including Stitch UI
    │   └── uploads/      # Temporary Resume upload destination
    └── templates/        # Jinja2 HTML Layouts (Including generic Base & Premium Index)
```

---

## 📜 License & Acknowledgements

Developed exclusively for educational purposes and internal KIIT prototyping. 
Powered by Google Generative AI.
