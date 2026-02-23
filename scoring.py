import re

# Expanded Professional Skill Set
SKILL_SET = [

    # Programming Languages
    "python", "java", "c", "c++", "c#", "javascript", "typescript",
    "go", "rust", "kotlin",

    # Backend Frameworks
    "spring", "spring boot", "django", "flask", "fastapi",
    "node.js", "express",

    # Databases
    "sql", "mysql", "postgresql", "mongodb", "oracle",
    "redis", "firebase",

    # Machine Learning / AI
    "machine learning", "deep learning", "nlp",
    "computer vision", "data science",
    "scikit-learn", "tensorflow", "pytorch",
    "xgboost", "lightgbm",

    # Data & Analytics
    "pandas", "numpy", "matplotlib", "seaborn",
    "power bi", "tableau",

    # DevOps / Cloud
    "docker", "kubernetes",
    "aws", "gcp", "azure",
    "ci/cd", "jenkins",

    # APIs / Web
    "rest api", "graphql", "microservices",

    # Tools
    "git", "github", "linux", "bash",

    # CS Fundamentals
    "data structures", "algorithms",
    "operating systems", "dbms",
    "object oriented programming",
]

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILL_SET:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.append(skill)

    return list(set(found_skills))


def skill_analysis(resume_text, job_description):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    matched = list(set(resume_skills) & set(jd_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    if len(jd_skills) > 0:
        overlap_score = len(matched) / len(jd_skills)
    else:
        overlap_score = 0

    return matched, missing, overlap_score