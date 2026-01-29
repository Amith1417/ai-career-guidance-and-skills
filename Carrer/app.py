import os
from database.db import get_courses_by_career, get_admin_stats
from auth import auth_bp
from config import Config
from flask import Flask, render_template, session, request, redirect, url_for, flash
print("Starting app...")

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
        prediction, confidence = predictor.predict(
            math, science, aptitude, coding, communication, interest)

        # Fetch related courses
        courses = get_courses_by_career(prediction)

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
        # return redirect(url_for('index')) # Check if we should allow this or not, keeping strict for now
        # Actually, let's allow it but warn, or just redirect.
        # Original code redirected to index.
        return redirect(url_for('index'))

    stats = get_admin_stats()

    # We might want careers list too? get_admin_stats returns dict.
    # The original admin.html expects 'careers' list too.
    # Let's add get_all_careers to the import and usage.
    from database.db import get_all_careers
    careers = get_all_careers()

    return render_template('admin.html', stats=stats, careers=careers)


if __name__ == '__main__':
    # Initialize DB on start (for demo purposes)
    from database.db import init_db
    print("Initializing Database...")
    init_db()
    print("Starting Flask Server...")
    app.run(debug=True, use_reloader=False)
