print("Starting app...")
from flask import Flask, render_template, session, request, redirect, url_for, flash
from config import Config
from auth import auth_bp
from database.db import get_db_connection
import os

app = Flask(__name__)
app.config.from_object(Config)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')

@app.route('/')
def index():
    return render_template('index.html', user=session.get('name'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return render_template('dashboard.html', user=session.get('name'))

@app.route('/career_test', methods=['GET', 'POST'])
def career_test():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    if request.method == 'POST':
        # Get form data
        math = float(request.form['math'])
        science = float(request.form['science'])
        aptitude = float(request.form['aptitude'])
        coding = float(request.form['coding'])
        communication = float(request.form['communication'])
        interest = request.form['interest']
        
        # Predict
        from ml.predictor import predictor
        prediction, confidence = predictor.predict(math, science, aptitude, coding, communication, interest)
        
        # Fetch related courses
        conn = get_db_connection()
        courses = []
        if conn:
            cursor = conn.cursor(dictionary=True)
            # Query courses linked to skills that are linked to the predicted career
            query = """
                SELECT c.title, c.provider, c.link 
                FROM courses c
                JOIN skills s ON c.skill_id = s.id
                JOIN career_skills cs ON s.id = cs.skill_id
                JOIN careers cr ON cs.career_id = cr.id
                WHERE cr.title = %s
            """
            cursor.execute(query, (prediction,))
            courses = cursor.fetchall()
            cursor.close()
            conn.close()
        
        return render_template('results.html', career=prediction, confidence=round(confidence, 2), courses=courses)
        
    return render_template('test.html')

@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    response = ""
    user_message = ""
    if request.method == 'POST':
        user_message = request.form['message']
        from ml.chatbot import chatbot
        response = chatbot.get_response(user_message)
        
    return render_template('chat.html', response=response, user_message=user_message)

@app.route('/admin')
def admin_dashboard():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Access denied. Admins only.', 'danger')
        return redirect(url_for('index'))
        
    conn = get_db_connection()
    stats = {}
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT COUNT(*) as count FROM users WHERE role='student'")
        stats['students'] = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM careers")
        stats['careers'] = cursor.fetchone()['count']
        
        cursor.execute("SELECT * FROM careers")
        careers = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
    return render_template('admin.html', stats=stats, careers=careers)

if __name__ == '__main__':
    # Initialize DB on start (for demo purposes)
    from database.db import init_db
    print("Initializing Database...")
    init_db()
    print("Starting Flask Server...")
    app.run(debug=True, use_reloader=False)

