from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('team.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, role TEXT, is_available INTEGER DEFAULT 1)')
    # Agar table khaali hai toh default team daal do
    if conn.execute('SELECT COUNT(*) FROM users').fetchone()[0] == 0:
        team = [
            ('Ameena', 'Frontend Developer', 1),
            ('Rahul', 'Backend Developer', 1),
            ('Priya', 'UI Designer', 0),
            ('Arjun', 'Project Manager', 1),
            ('Sara', 'QA Tester', 0),
        ]
        conn.executemany('INSERT INTO users (name, role, is_available) VALUES (?,?,?)', team)
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = get_db()
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    return render_template('index.html', users=users)

@app.route('/toggle/<int:user_id>', methods=['POST'])
def toggle(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id=?', (user_id,)).fetchone()
    new_status = 0 if user['is_available'] else 1
    conn.execute('UPDATE users SET is_available=? WHERE id=?', (new_status, user_id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)