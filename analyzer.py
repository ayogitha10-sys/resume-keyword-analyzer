"""Plain Python. No packages or external services required."""
SKILLS = {
    "Python": [], "SQL": [], "Pandas": [], "NumPy": [],
    "Machine Learning": ["ML"], "Power BI": ["powerbi", "power-bi"],
    "Java": [], "JavaScript": ["JS"], "C++": [], "C#": [], "HTML": [],
    "CSS": [], "Git": [], "GitHub": [], "Excel": ["Microsoft Excel"],
    "Scikit-learn": ["sklearn", "scikit learn"], "TensorFlow": [], "PyTorch": [],
    "Natural Language Processing": ["NLP"], "Deep Learning": [],
    "Data Structures and Algorithms": ["DSA"], "Streamlit": [], "FastAPI": [],
    "SQLite": [], "PostgreSQL": ["postgres"], "MySQL": [], "Tableau": [],
    "Data Analysis": [], "Data Visualization": ["data visualisation"],
    "Statistics": [], "Docker": [], "AWS": ["Amazon Web Services"],
    "Azure": [], "Spark": ["pyspark"], "Airflow": [], "ETL": [],
    "Linux": [], "Agentic AI": [], "LangChain": [], "LangGraph": [],
    "Retrieval-Augmented Generation": ["RAG", "retrieval augmented generation"],
    "Large Language Models": ["LLM", "LLMs", "large language model"],
    "REST API": ["REST APIs", "RESTful API"], "React": ["react.js"],
}


def normalize(text):
    """Keep letters, numbers and the symbols needed for C++ and C#."""
    chars = []
    for char in text.lower():
        if char.isalnum() or char in "+#":
            chars.append(char)
        else:
            chars.append(" ")
    return " ".join("".join(chars).split())


def vocabulary(extra=""):
    """An alias maps back to just one display name."""
    lookup = {}
    for name, aliases in SKILLS.items():
        for term in [name] + aliases:
            lookup[normalize(term)] = name
    for term in extra.split(","):
        key = normalize(term)
        if key and key not in lookup:
            lookup[key] = term.strip()
    return lookup


def find_skills(text, lookup):
    """Keep the first matching source line for every distinct skill."""
    found = {}
    for line in text.splitlines():
        words = " " + normalize(line) + " "
        for term, name in lookup.items():
            if " " + term + " " in words and name not in found:
                found[name] = line.strip()
    return found


def analyze(job, resume, extra=""):
    if not job.strip() or not resume.strip():
        raise ValueError("Enter both a job description and a résumé.")
    lookup = vocabulary(extra)
    wanted = find_skills(job, lookup)
    present = find_skills(resume, lookup)
    matched = sorted(set(wanted) & set(present))
    missing = sorted(set(wanted) - set(present))
    other = sorted(set(present) - set(wanted))
    score = None
    if wanted:
        score = round(100 * len(matched) / len(wanted), 1)
    return {"score": score, "matched": matched, "missing": missing,
            "other": other, "job": wanted, "resume": present}
# The title before the first recognized section is treated as a header.
HEADINGS = {
    "Skills": ["skills", "technical skills", "key skills", "core competencies", "technologies"],
    "Experience": ["experience", "professional experience", "internships", "work experience", "employment history", "internship experience", "employment"],
    "Projects": ["projects", "academic projects", "personal projects", "selected projects", "project experience"],
    "Education": ["education", "academic qualifications", "education details", "academic background"],
    "Summary": ["profile", "professional summary", "summary", "career objective", "objective", "about me"],
    "Other": ["certifications", "awards", "languages", "achievements", "interests", "references", "activities"]
}


def sections(text):
    parts = {"Header": []}
    current = "Header"
    labels = {title: group for group, names in HEADINGS.items() for title in names}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        first, colon, rest = line.partition(":")
        title = normalize(first)
        if title in labels:
            current = labels[title]
            parts.setdefault(current, [])
            if colon and rest.strip():
                parts[current].append(rest.strip())
        else:
            parts[current].append(line)
    return {key: "\n".join(value) for key, value in parts.items()}


def review(text, result):
    parts = sections(text)
    email = any("@" in w and w.split("@")[0] and "." in w.split("@")[-1].strip(".")
                for w in text.split())
    work = (parts.get("Experience","") + "\n" + parts.get("Projects","")).strip()
    verbs = "built created developed analyzed analysed trained deployed tested automated reduced improved implemented designed managed delivered engineered maintained processed led wrote optimized increased".split()
    active = any(normalize(line).split()[:1] and normalize(line).split()[0] in verbs
                 for line in work.splitlines())
    measured = any(any(c.isdigit() for c in line) and
                   ("%" in line or any(w in normalize(line).split() for w in
                   "tests records users rows files hours minutes reports students transactions seconds".split()))
                   for line in work.splitlines())
    checks = [
        ("Contact email", email, 5, "Add a professional email near your name or check its extracted spelling."),
        ("Skills section", bool(parts.get("Skills")), 5, "Use a Skills heading followed by tools you can demonstrate."),
        ("Education section", bool(parts.get("Education")), 5, "Use Education on its own line, then your degree, institution and year."),
        ("Experience or projects", bool(work), 10, "Add a Projects or Experience heading and describe your contribution."),
        ("Action-led example", active, 5, "Begin a project line with a specific verb such as Built, Tested or Analyzed."),
        ("Evidence of scale", measured, 10, "Include a verified number with context, such as records processed or tests passed. Never invent figures.")
    ]
    points = sum(weight for _, passed, weight, _ in checks if passed)
    total = len(result["job"])
    keyword_points = round(60 * len(result["matched"]) / total) if total else None
    return parts, checks, keyword_points, points
