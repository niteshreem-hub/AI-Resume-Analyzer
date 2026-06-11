from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

skills_db = [
    "python",
    "sql",
    "java",
    "html",
    "css",
    "javascript",
    "aws",
    "docker",
    "machine learning",
    "flask",
    "git",
    "github"
]

@app.route("/", methods=["GET", "POST"])
def home():

    score = None
    matched = []
    missing = []

    if request.method == "POST":

        file = request.files["resume"]
        jd = request.form["jd"]

        pdf = PyPDF2.PdfReader(file)

        resume_text = ""

        for page in pdf.pages:
            resume_text += page.extract_text()

        resume_text = resume_text.lower()
        jd = jd.lower()

        resume_skills = []
        jd_skills = []

        for skill in skills_db:

            if skill in resume_text:
                resume_skills.append(skill)

            if skill in jd:
                jd_skills.append(skill)

        matched = list(set(resume_skills) & set(jd_skills))
        missing = list(set(jd_skills) - set(resume_skills))

        if len(jd_skills) > 0:
            score = round((len(matched) / len(jd_skills)) * 100, 2)
        else:
            score = 0

    return render_template(
        "index.html",
        score=score,
        matched=matched,
        missing=missing
    )

if __name__ == "__main__":
    app.run(debug=True)