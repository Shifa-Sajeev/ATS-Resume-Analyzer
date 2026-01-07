from flask import Flask, render_template, request
import os

from resume_parser import extract_text
from scoring import calculate_ats_score

app = Flask(__name__)   # ✅ app CREATED FIRST

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])   # ✅ now app exists
def index():
    score = None
    matched = []
    missing = []

    if request.method == "POST":
        resume_file = request.files["resume"]
        jd_text = request.form["jd"]

        if resume_file:
            resume_path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
            resume_file.save(resume_path)

            resume_text = extract_text(resume_path)

            score, matched, missing = calculate_ats_score(resume_text, jd_text)

    return render_template(
        "index.html",
        score=score,
        matched=matched,
        missing=missing
    )

if __name__ == "__main__":
    app.run(debug=True)
