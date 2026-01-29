# AI-Based Smart Career Guidance System

## Overview
This is a full-stack AI-based Career Guidance System that helps students identify the best career paths based on their skills, aptitude, and interests. It includes a random forest ML model for career prediction, a resume analyzer, and a career chatbot.

## Features
- **User Authentication**: Secure Login/Register for Students and Admins.
- **Career Prediction**: ML model predicts career based on aptitude scores.
- **Skill Gap Analysis**: Resume parsing to identify missing skills.
- **Course Recommendations**: Suggests courses for the predicted career.
- **Chatbot**: Built-in AI assistant for career queries.
- **Admin Dashboard**: Manage careers and view analytics.

## Tech Stack
- **Backend**: Flask (Python)
- **Database**: MySQL
- **ML/AI**: Scikit-Learn, Pandas, NLP (Spacy/NLTK)
- **Frontend**: HTML, CSS, Bootstrap

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- MySQL Server

### 2. Installation
1. Clone the repository or extract the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: If you face issues with `mysql-connector-python`, ensure you have the C++ Build Tools installed or try a pre-compiled binary.*

### 3. Database Setup
1. Open your MySQL client (e.g., Workbench).
2. Create a user `root` with empty password (or update `config.py` with your credentials).
3. The application will automatically create the database `career_guidance_db` and tables on the first run.

### 4. Machine Learning Model
Before running the app, generate the dummy data and train the model:
```bash
python ml/generate_data.py
python ml/train_model.py
```
This will create `ml/career_model.pkl`.

### 5. Running the Application
Run the Flask server:
```bash
python app.py
```
Access the application at `http://127.0.0.1:5000`.

## Usage
- **Register** a new account.
- **Login** to access the dashboard.
- **Take the Career Test** to get recommendations.
- **Upload Resume** to check compatibility.
- **Chat** with the AI assistant.

## Admin Access
- To access the admin dashboard, you need to manually set a user's role to 'admin' in the database:
  ```sql
  UPDATE users SET role='admin' WHERE email='your_email@example.com';
  ```
- Then go to `/admin`.
