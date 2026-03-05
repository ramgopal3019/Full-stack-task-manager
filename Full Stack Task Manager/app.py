from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# Database connection
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# Create table if not exists
conn = sqlite3.connect("database.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS tasks(
id INTEGER PRIMARY KEY AUTOINCREMENT,
task TEXT NOT NULL
)
""")
conn.close()


# Home page (Read)
@app.route('/')
def index():
    conn = get_db()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)


# Add task (Create)
@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    conn = get_db()
    conn.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()
    conn.close()
    return redirect('/')


# Delete task (Delete)
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')


# Update task (Update)
@app.route('/update/<int:id>', methods=['GET','POST'])
def update(id):

    conn = get_db()

    if request.method == 'POST':
        task = request.form['task']
        conn.execute("UPDATE tasks SET task=? WHERE id=?", (task,id))
        conn.commit()
        conn.close()
        return redirect('/')

    task = conn.execute("SELECT * FROM tasks WHERE id=?", (id,)).fetchone()
    conn.close()

    return render_template("update.html", task=task)


if __name__ == "__main__":
    app.run(debug=True)