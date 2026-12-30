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
