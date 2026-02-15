from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    # חיבור לבסיס הנתונים שיצרנו קודם
    conn = sqlite3.connect('jobs_israel.db')
    conn.row_factory = sqlite3.Row # מאפשר לנו לגשת לנתונים לפי שם העמודה
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    # שליפת כל המשרות מהטבלה
    jobs = conn.execute('SELECT * FROM jobs ORDER BY date_found DESC').fetchall()
    conn.close()
    return render_template('index.html', jobs=jobs)

if __name__ == '__main__':
    app.run(debug=True)