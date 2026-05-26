from flask import Flask, render_template, request, redirect, url_for , flash

from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'flash message'

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'curd_app'
mysql = MySQL(app)

@app.route('/')
def Index():
    Cur = mysql.connection.cursor()
    Cur.execute("SELECT * FROM students")
    data = Cur.fetchall()
    Cur.close()
    return render_template('index.html' , students = data)

@app.route('/insert' , methods=['POST'])
def insert():
    if request.method == 'POST':
        flash('Data Inserted Successfully')

        name = request.form['name']
        email= request.form['email']
        phone= request.form['phone']
        Cur = mysql.connection.cursor()
        Cur.execute("""
        INSERT INTO students
        (name ,email , phone ) 
        VALUES (%s,%s,%s)""",(name, email, phone))
        AUTO_INCREMENT=1000
        mysql.connection.commit()
        return redirect(url_for('Index'))

@app.route('/update' , methods=['POST'])
def update():
    if request.method == 'POST':
        flash('Data Updated Successfully')
        id_data = request.form['id']
        name = request.form['name']
        email= request.form['email']
        phone= request.form['phone']
        Cur = mysql.connection.cursor()
        Cur.execute("""
        UPDATE students 
        SET name = %s, email = %s, phone = %s , update_at = NOW()
        WHERE id = %s AND update_at IS NULL
        """, (name, email, phone, id_data))
        mysql.connection.commit()
        if Cur.rowcount == 0:
            flash('This record has already been updated once. No further updates allowed.')
        else:
            flash('Data Updated Successfully')

        return redirect(url_for('Index'))


@app.route('/delete/<string:id_data>' , methods=['GET','POST'])
def delete(id_data):
    flash('Data Deleted Successfully')

    Cur = mysql.connection.cursor()
    Cur.execute("""
    DELETE FROM students 
    WHERE id = %s
    """, (id_data))
    mysql.connection.commit()
    return redirect(url_for('Index'))

if __name__ == '__main__':
    app.run(debug=True)