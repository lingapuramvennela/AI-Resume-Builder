from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')

def home():
    return render_template("index.html")


@app.route('/generate', methods=["POST"])

def generate():

    name=request.form["name"]
    education=request.form["education"]
    skills=request.form["skills"]

    resume=f"""
Name: {name}

Education:
{education}

Skills:
{skills}

Career Objective:
Seeking opportunities to apply skills.
"""

    return render_template(
        "result.html",
        resume=resume
    )


if __name__=="__main__":
    app.run(debug=True)