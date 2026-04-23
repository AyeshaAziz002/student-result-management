from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def student_details():
    return render_template('student_details.html')


@app.route('/marks', methods=['POST'])
def marks():
    name = request.form['name']
    roll = request.form['roll']
    division = request.form['division']
    semester = request.form['semester']

    return render_template(
        'marks.html',
        name=name,
        roll=roll,
        division=division,
        semester=semester
    )


@app.route('/result', methods=['POST'])
def result():
    name = request.form['name']
    roll = request.form['roll']
    division = request.form['division']
    semester = request.form['semester']

    maths = int(request.form['maths'])
    science = int(request.form['science'])
    english = int(request.form['english'])

    total = maths + science + english
    percentage = total / 3

    if percentage >= 75:
        grade = "A"
        remarks = "Excellent"
        status = "Pass"
    elif percentage >= 60:
        grade = "B"
        remarks = "Very Good"
        status = "Pass"
    elif percentage >= 40:
        grade = "C"
        remarks = "Good"
        status = "Pass"
    else:
        grade = "Fail"
        remarks = "Needs Improvement"
        status = "Fail"

    return render_template(
        'result.html',
        name=name,
        roll=roll,
        division=division,
        semester=semester,
        maths=maths,
        science=science,
        english=english,
        total=total,
        percentage=percentage,
        grade=grade,
        status=status,
        remarks=remarks
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
