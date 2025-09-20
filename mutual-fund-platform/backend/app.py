from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DATABASE_FILE = "mutual_funds.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            role TEXT NOT NULL
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS funds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            risk TEXT NOT NULL,
            return_val TEXT NOT NULL
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fund TEXT NOT NULL,
            note TEXT NOT NULL
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL
        )
    ''')

    cursor = conn.cursor()

    # Seed users
    if cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        users_to_add = [
            ('admin', 'Admin'),
            ('investor', 'Investor'),
            ('advisor', 'Advisor'),
            ('analyst', 'Analyst')
        ]
        conn.executemany("INSERT INTO users (username, role) VALUES (?, ?)", users_to_add)

    # Seed funds
    if cursor.execute("SELECT COUNT(*) FROM funds").fetchone()[0] == 0:
        funds_to_add = [
            ('Equity Fund', 'High', '12%'),
            ('Debt Fund', 'Low', '6%'),
            ('Balanced Fund', 'Medium', '8%')
        ]
        conn.executemany("INSERT INTO funds (name, risk, return_val) VALUES (?, ?, ?)", funds_to_add)

    conn.commit()
    conn.close()

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get("username")

    conn = get_db_connection()
    user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    conn.close()

    if user:
        return jsonify({"username": user['username'], "role": user['role']})
    return jsonify({"error": "User not found"}), 404

@app.route('/funds', methods=['GET', 'POST'])
def handle_funds():
    conn = get_db_connection()
    if request.method == 'GET':
        funds = conn.execute("SELECT id, name, risk, return_val as 'return' FROM funds").fetchall()
        conn.close()
        return jsonify([dict(row) for row in funds])
    else:
        data = request.json
        conn.execute("INSERT INTO funds (name, risk, return_val) VALUES (?, ?, ?)",
                     (data['name'], data['risk'], data['return']))
        conn.commit()
        conn.close()
        return jsonify({"message": "Fund added"}), 201

@app.route('/recommendations', methods=['GET', 'POST'])
def handle_recommendations():
    conn = get_db_connection()
    if request.method == 'GET':
        recs = conn.execute("SELECT fund, note FROM recommendations").fetchall()
        conn.close()
        return jsonify([dict(row) for row in recs])
    else:
        data = request.json
        conn.execute("INSERT INTO recommendations (fund, note) VALUES (?, ?)",
                     (data['fund'], data['note']))
        conn.commit()
        conn.close()
        return jsonify({"message": "Recommendation added"}), 201

@app.route('/analysis', methods=['GET', 'POST'])
def handle_analysis():
    conn = get_db_connection()
    if request.method == 'GET':
        analysis = conn.execute("SELECT text FROM analysis").fetchall()
        conn.close()
        return jsonify([dict(row) for row in analysis])
    else:
        data = request.json
        conn.execute("INSERT INTO analysis (text) VALUES (?)", (data['text'],))
        conn.commit()
        conn.close()
        return jsonify({"message": "Analysis added"}), 201

if __name__ == "__main__":
    create_tables()
    app.run(debug=True)
