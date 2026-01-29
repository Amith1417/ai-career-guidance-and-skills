from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database.supabase_client import supabase

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form.get('role', 'student')

        try:
            # Sign up with Supabase
            res = supabase.auth.sign_up({
                "email": email,
                "password": password,
                "options": {
                    "data": {
                        "name": name,
                        "role": role
                    }
                }
            })

            if res.user:
                # Setup initial profile if student
                if role == 'student':
                    # We might want to create a row in student_profiles
                    # Note: RLS might block this if not authenticated as the user yet,
                    # but typically signup returns a session or we can auto-create via triggers.
                    # For simplicity, we'll assume the user needs to complete profile later or insert here if allowed.
                    try:
                        supabase.table('student_profiles').insert(
                            {'user_id': res.user.id}).execute()
                    except:
                        pass  # Ignore if it fails, maybe they can set it up later

                flash('Registration successful! Please login.', 'success')
                return redirect(url_for('auth.login'))
            else:
                flash('Registration failed. Please try again.', 'danger')

        except Exception as e:
            flash(f'Error: {str(e)}', 'danger')

    return render_template('register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        try:
            res = supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })

            if res.user:
                session['user_id'] = res.user.id
                session['access_token'] = res.session.access_token
                # Get metadata
                meta = res.user.user_metadata
                session['name'] = meta.get('name', 'User')
                session['role'] = meta.get('role', 'student')

                flash('Login successful!', 'success')
                return redirect(url_for('index'))

        except Exception as e:
            flash(f'Login failed: {str(e)}', 'danger')

    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    try:
        supabase.auth.sign_out()
    except:
        pass
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
