from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from services.user_service import UserService
from models.user import User
import os

app = Flask(__name__, template_folder='templates', static_folder='static')

# Configuration for production and development
app.config['ENV'] = os.environ.get('FLASK_ENV', 'development')
app.config['DEBUG'] = app.config['ENV'] == 'development'
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

user_service = UserService()

# Home - List all users
@app.route('/')
@app.route('/users')
def list_users():
    try:
        users = user_service.get_all_users()
        success_message = session.pop('success_message', None)
        return render_template('index.html', users=users, success_message=success_message)
    except Exception as e:
        return render_template('index.html', users=[], error=str(e))

# Create user - Show form
@app.route('/users/create', methods=['GET'])
def create_form():
    return render_template('create.html')

# Create user - Save to database
@app.route('/users', methods=['POST'])
def create_user():
    try:
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        
        user_service.create_user(name, email)
        session['success_message'] = 'User created successfully!'
        return redirect(url_for('list_users'))
    except ValueError as e:
        return render_template('create.html', error=str(e)), 400
    except Exception as e:
        return render_template('create.html', error=str(e)), 400

# View user details
@app.route('/users/<int:user_id>')
def view_user(user_id):
    try:
        user = user_service.get_user(user_id)
        if not user:
            return render_template('view.html', error='User not found'), 404
        success_message = session.pop('success_message', None)
        return render_template('view.html', user=user, success_message=success_message)
    except Exception as e:
        return render_template('view.html', error=str(e)), 500

# Edit user - Show form
@app.route('/users/<int:user_id>/edit', methods=['GET'])
def edit_form(user_id):
    try:
        user = user_service.get_user(user_id)
        if not user:
            return render_template('edit.html', error='User not found'), 404
        return render_template('edit.html', user=user)
    except Exception as e:
        return render_template('edit.html', error=str(e)), 500

# Update user - Save changes
@app.route('/users/<int:user_id>', methods=['POST'])
def update_user(user_id):
    try:
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        
        user_service.update_user(user_id, name, email)
        session['success_message'] = 'User updated successfully!'
        return redirect(url_for('view_user', user_id=user_id))
    except ValueError as e:
        user = user_service.get_user(user_id)
        return render_template('edit.html', user=user, error=str(e)), 400
    except Exception as e:
        user = user_service.get_user(user_id)
        return render_template('edit.html', user=user, error=str(e)), 400

# Delete user
@app.route('/users/<int:user_id>/delete', methods=['POST'])
def delete_user(user_id):
    try:
        # Debug logging to help track delete behavior
        print(f"[DELETE] Received request to delete user_id={user_id}")
        print("[DELETE] Before delete, users:", user_service.get_all_users())
        user_service.delete_user(user_id)
        print("[DELETE] After delete, users:", user_service.get_all_users())
        session['success_message'] = 'User deleted successfully!'
        return redirect(url_for('list_users'))
    except Exception as e:
        print(f"[DELETE] Error deleting user {user_id}:", e)
        session['error_message'] = f'Error deleting user: {str(e)}'
        return redirect(url_for('list_users')), 500

if __name__ == "__main__":
    # Get environment variables for production
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    host = '0.0.0.0' if not debug else 'localhost'
    
    app.run(debug=debug, host=host, port=port)