"""Flask todo application with SQLite database."""
from flask import Flask, g
import sqlite3

app = Flask(__name__)
DATABASE = 'todo.db'

def get_db():
    """Get database connection from Flask g object or create new one.

    Returns:
        SQLite database connection with Row factory.
    """
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(_exception):
    """Close database connection on application context teardown.

    Args:
        _exception: Exception info if any (unused).
    """
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    """Initialize database and create tasks table if it doesn't exist."""
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed BOOLEAN NOT NULL DEFAULT 0
            )
        ''')
        db.commit()

init_db()
