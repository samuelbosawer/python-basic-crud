from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

#create database 
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT)')
    conn.close()
    
init_db()

# READ 
@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    return render_template('index.html', students=students)

#CREATE
@app.route('/create', methods=['GET','POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        conn = sqlite3.connect('database.db')
        conn.execute('INSERT INTO students (name, email) VALUES (?,?)',(name,email))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('create.html')

@app.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    conn = sqlite3.connect('database.db')
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        conn = sqlite3.connect('database.db')
        conn.execute('UPDATE students SET name=?, email=? WHERE id=?', (name, email,id))
        conn.commit()
        conn.close()
        return redirect('/')
    student = conn.execute('SELECT * FROM students WHERE id=?', (id,)).fetchone()
    conn.close()
    return render_template('edit.html', student=student)

@app.route('/delete/<int:id>')
def delete(id):
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('DELETE FROM students WHERE id = ?', (id,))
        conn.commit()
        conn.close()
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
