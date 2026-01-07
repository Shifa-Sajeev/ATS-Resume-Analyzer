def calculate_ats_score(resume_text, jd_text):
    resume_words = set(resume_text.lower().split())
    jd_words = set(jd_text.lower().split())

    matched = list(resume_words & jd_words)
    missing = list(jd_words - resume_words)

    if len(jd_words) == 0:
        score = 0
    else:
        score = int((len(matched) / len(jd_words)) * 100)

    return score, matched[:10], missing[:10]
