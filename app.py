from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('medicines.db')
    conn.execute('CREATE TABLE IF NOT EXISTS medicines (id INTEGER PRIMARY KEY, name TEXT, dose TEXT, time TEXT, status TEXT)')
    conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect('medicines.db')
    data = conn.execute('SELECT * FROM medicines').fetchall()
    conn.close()
    return render_template('index.html', medicines=data)

@app.route('/add', methods=['GET','POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        dose = request.form['dose']
        time = request.form['time']
        conn = sqlite3.connect('medicines.db')
        conn.execute("INSERT INTO medicines (name,dose,time,status) VALUES (?,?,?,'Pending')", (name,dose,time))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add.html')

@app.route('/taken/<int:id>')
def taken(id):
    conn = sqlite3.connect('medicines.db')
    conn.execute("UPDATE medicines SET status='Taken' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)