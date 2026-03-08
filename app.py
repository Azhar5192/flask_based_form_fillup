"""
Flask application for user data collection and storage.
"""
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    """User model for storing form data."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    contact = db.Column(db.String(50), nullable=False)
    qualification = db.Column(db.String(200), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    state = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    
    

    def __repr__(self):
        return f'<User {self.name}>'


@app.route('/')
def index():
    """Display the registration form."""
    return render_template('form.html')


@app.route('/submit', methods=['POST'])
def submit():
    """Handle form submission and save to database."""
    try:
        user = User(
            name=request.form.get('name', '').strip(),
            age=int(request.form.get('age', 0)),
            contact=request.form.get('contact', '').strip(),
            qualification=request.form.get('qualification', '').strip(),
            country=request.form.get('country', '').strip(),
            state=request.form.get('state', '').strip(),
            city=request.form.get('city', '').strip(),
           
            
        )
        db.session.add(user)
        db.session.commit()
        flash('Your data has been saved successfully!', 'success')
    except ValueError:
        flash('Please enter a valid age.', 'error')
    except Exception as e:
        db.session.rollback()
        flash('An error occurred. Please try again.', 'error')
    return redirect(url_for('index'))


@app.route('/users')
def users():
    """Display registered users (names only)."""
    all_users = User.query.order_by(User.id.desc()).all()
    return render_template('users.html', users=all_users)


with app.app_context():
    db.create_all()


if __name__ == '__main__':
    app.run(debug=True)
