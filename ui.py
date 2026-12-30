from browser import document as d, html, window

examples = {
    "Data analyst": (
        "Use Python, SQL and Pandas to clean sales records.\nBuild Power BI dashboards and use Excel for reports.\nExplain findings using statistics.",
        "Analyzed monthly sales in Python using Pandas.\nWrote SQL queries to compare regional totals.\nCreated a PowerBI dashboard and tracked changes with Git."),
    "ML engineer": (
        "Develop machine learning models in Python with scikit-learn.\nServe predictions with FastAPI and Docker.",
        "Built an ML classifier in Python using sklearn.\nCompared predictions with a baseline using Pandas."),
    "Data engineer": (
        "Write SQL and Python for ETL jobs.\nSchedule tasks with Airflow and transform data using Spark on AWS.",
        "Created ETL jobs in Python and SQL.\nProcessed files in PySpark and stored them on Amazon Web Services.")
}


def show(event=None):
    d["message"].text = ""
    d["report"].hidden = True
    try:
        result = analyze(d["job"].value, d["resume"].value, d["extra"].value)
    except ValueError as error:
        d["message"].text = str(error)
        return
    score = result["score"]
    d["score"].text = "N/A" if score is None else f"{score:.1f}%"
    d["bar"].value = score or 0
    d["summary"].text = f'{len(result["matched"])} of {len(result["job"])} job skills found'
    for group in ["matched", "missing", "other"]:
        box = d[group]
        box.clear()
        for name in result[group]:
            box <= html.SPAN(name)
        if not result[group]:
            box <= html.SMALL("None")
    d["proof"].clear()
    for name in result["matched"] + result["missing"]:
        item = html.DETAILS()
        item <= html.SUMMARY(name)
        for field, label in [("job", "Job"), ("resume", "Résumé")]:
            line = result[field].get(name, "No matching line")
            item <= html.P(label + " · " + line)
        d["proof"] <= item
    if score is None:
        tip = "No recognized job skills. Add a keyword from the job description below the text boxes."
    elif result["missing"]:
        tip = "Check " + result["missing"][0] + " first. If you have used it, describe a real task and its result. Otherwise, keep it as a learning goal."
    else:
        tip = "All recognized job skills appear. Review the evidence below to check that each claim is supported."
    d["tip"].text = tip
    d["report"].hidden = False


def load(event=None):
    d["job"].value, d["resume"].value = examples[d["sample"].value]
    d["extra"].value = ""
    show()


def dirty(event):
    d["report"].hidden = True
    d["message"].text = "Select Analyze to update your results."


def clear(event):
    for key in ["resume", "job", "extra"]:
        d[key].value = ""
    d["report"].hidden = True
    d["proof"].clear()
    d["message"].text = "Ready for your own text."
    d["job"].focus()


for key in ["job", "resume", "extra"]:
    d[key].bind("input", dirty)
d["go"].bind("click", show)
d["load"].bind("click", load)
d["clear"].bind("click", clear)
d["dictionary"].text = " · ".join(sorted(SKILLS))
load()
d["controls"].disabled = False
