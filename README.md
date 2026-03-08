# User Registration Flask App

A Flask application with a beautiful dark-themed UI for collecting and storing user data.

## Setup

1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   python app.py
   ```

4. Open http://127.0.0.1:5000 in your browser.

## Features

- **Form fields:** Name, Contact, Address (Country/State/City), Age, Qualification
- **SQLite database:** Data is stored in `instance/users.db`
- **Success/Error messages:** Flash messages after form submission
- **Users list:** View all registered users at `/users`

## Project Structure

```
cursor_AI/
├── app.py              # Flask application and database models
├── requirements.txt
├── instance/           # SQLite database (created automatically)
├── static/
│   └── style.css       # Styling
└── templates/
    ├── base.html
    ├── form.html
    └── users.html
```
