# 🎓 EquiLearnia – An AI Tutor for Every Learner

EquiLearnia is an AI-powered personalized learning platform built using Python, Streamlit, and Google Gemini.

It helps learners understand topics at their own pace through diagnostic assessments, personalized lessons, and practice questions.

The goal is to make learning more accessible, interactive, and personalized for everyone.
## 🌐 Live Demo

Try EquiLearnia here: [https://equilearnia.streamlit.app](https://equilearnia.streamlit.app)

## 💡 Problem Statement

Every learner has a different learning pace, level of understanding, and learning requirement. Traditional learning approaches often provide the same content to everyone, making it difficult for learners to identify their knowledge gaps and receive personalized guidance.

## 🚀 Our Solution

EquiLearnia uses AI to create a personalized learning experience for each learner.

It first assesses the learner's existing knowledge, identifies areas that need improvement, and generates a customized lesson. Learners can then practice what they have learned through AI-generated questions and track their progress.

## ✨ Key Features

- **AI-Powered Diagnostic Assessment:** Evaluates the learner's existing knowledge through AI-generated questions.
- **Personalized Lessons:** Generates lessons based on the learner's assessment results and knowledge gaps.
- **Practice Questions:** Provides additional questions to strengthen understanding.
- **Instant AI Feedback:** Evaluates answers and provides explanations and corrections.
- **Learning Progress Tracking:** Tracks topics learned, assessments completed, scores, and learning history.
- **Multiple Subjects and Learning Levels:** Supports different categories, subjects, topics, and difficulty levels.
- **Interactive Dashboard:** Displays learning statistics, weekly goals, and achievements.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered question generation, lesson creation, and answer evaluation |
| HTML & CSS | Custom interface styling |
| Git & GitHub | Version control and project hosting |

## 🔄 How EquiLearnia Works

1. **Choose Learning Preferences:** Select a category, subject, topic, and difficulty level.
2. **Diagnostic Assessment:** Answer three AI-generated questions to evaluate your existing knowledge.
3. **Personalized Learning:** Receive an AI-generated lesson based on your assessment results.
4. **Practice:** Attempt additional questions to strengthen your understanding.
5. **Instant Evaluation:** Get scores, feedback, and explanations for your answers.
6. **Track Progress:** View your learning history, average scores, completed assessments, and achievements.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/apoorvaannaanoop/EquiLearnia.git
```

### 2. Navigate to the project folder

```bash
cd EquiLearnia
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a file named `.streamlit/secrets.toml` and add:

```toml
GEMINI_API_KEY = "your-gemini-api-key"
```

Replace the placeholder with your own Gemini API key. Never share or upload this file.

### 7. Run the application

```bash
streamlit run app.py
```

## 🔮 Future Improvements

- Support for additional languages and subjects.
- More interactive learning activities.
- Improved learner analytics and progress insights.
- Enhanced personalization based on individual learning patterns.
- Additional accessibility features for diverse learners.

## 👩‍💻 Project Information

**Project Name:** EquiLearnia

**Challenge:** C3 – A Tutor for Every Learner

**Track:** LLM Apps

**Built With:** Python, Streamlit, and Google Gemini API

**Purpose:** To make personalized AI-powered learning accessible to everyone.

---

*Built as my first AI application project for Homingo Hackathon 2026.*
