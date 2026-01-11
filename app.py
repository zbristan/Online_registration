import os
import time
from fileinput import filename
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Bri653$$",
        database="my_first_db"
    )

@app.route('/')
def index():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def registration():

    GCE_OL_slip_or_certificate = request.files.get("GCE_OL_slip_or_certificate")
    GCE_AL_slip_or_certificate = request.files.get("GCE_AL_slip_or_certificate")
    other_certificate_for_post_graduate = request.files.get("other_certificate_for_post_graduate")

    def save_file(file):
        if file.filename != "":
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            return filepath
        return None

    photo1_path = save_file(GCE_OL_slip_or_certificate)
    photo2_path = save_file(GCE_AL_slip_or_certificate)
    photo3_path = save_file(other_certificate_for_post_graduate)

    data = {
        "full_name": request.form.get("full_name"),
        "date_of_birth": request.form.get("date_of_birth"),
        "place_of_birth": request.form.get("place_of_birth"),
        "age": request.form.get("age"),
        "sex": request.form.get("sex"),
        "nationality": request.form.get("nationality"),
        "address": request.form.get("address"),
        "email": request.form.get("email"),
        "phone": request.form.get("phone"),
        "parents_name": request.form.get("parents_name"),
        "parents_phone": request.form.get("parents_phone"),
        "program": request.form.get("program"),
        "GCE_OL_slip_or_certificate": photo1_path,
        "GCE_AL_slip_or_certificate": photo2_path,
        "other_certificate_for_post_graduate": photo3_path,
        "entering_level": request.form.get("entering_level"),


    }
    db = get_db()
    cur = db.cursor()
    cur.execute("""INSERT INTO registration 
                (full_name, date_of_birth, place_of_birth, age, sex, nationality, address, email, phone, parents_name,
                 parents_phone, program, GCE_OL_slip_or_certificate, GCE_AL_slip_or_certificate,
                  other_certificate_for_post_graduate, entering_level)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                tuple(data.values()))
    db.commit()
    cur.close()
    db.close()
    return "Registration successful!"

if __name__ == '__main__':
    app.run(debug=True)
