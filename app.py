from flask import Flask, render_template, request

app = Flask(__name__)

# The "Database" - Dictionary containing student records
STUDENTS = {
    "23-1599": {
        "name": "Justine C. Torio",
        "course": "BSCS",
        "set": "Januarian",
        "status": "ENROLLED",
        "year": "3rd Year"
    },
    "22-52678": {
        "name": "Jann Gabrielle Gervacio",
        "course": "BSED",
        "set": "N/A",
        "status": "ENROLLED",
        "year": "3rd Year"
    }
}

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/verify', methods=['POST'])
def verify():
    sid = request.form.get('student_id')
    if sid in STUDENTS:
        # Passes the specific student dictionary and their ID to the ID card page
        return render_template('id_card.html', student=STUDENTS[sid], id_num=sid)
    return "<h3>ID Number Not Found.</h3><a href='/'>Go Back</a>"

if __name__ == '_main_':
    app.run(host='0.0.0.0', port=5000, debug=True)


