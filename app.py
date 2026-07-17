from flask import Flask,render_template,request,redirect
import sqlite3
app=Flask(__name__)
def init():
 c=sqlite3.connect('college.db')
 c.execute('CREATE TABLE IF NOT EXISTS admission(id INTEGER PRIMARY KEY,name TEXT,email TEXT,mobile TEXT,course TEXT)')
 c.commit();c.close()
init()
@app.route('/')
def i(): return render_template('index.html')
@app.route('/admission')
def a(): return render_template('admission.html')
@app.post('/submit')
def s():
 d=request.form
 c=sqlite3.connect('college.db')
 c.execute('INSERT INTO admission(name,email,mobile,course) VALUES(?,?,?,?)',(d['name'],d['email'],d['mobile'],d['course']))
 c.commit();c.close()
 return render_template('success.html')
@app.route('/admin')
def ad():
 c=sqlite3.connect('college.db')
 rows=c.execute('select * from admission').fetchall();c.close()
 return render_template('admin.html',rows=rows)
app.run(debug=True)
