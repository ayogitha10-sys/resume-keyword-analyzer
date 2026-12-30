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


def fill_rows():
    d["rows"].clear()
    for key, text in sections(d["resume"].value).items():
        if key == "Header" or text:
            label = html.LABEL("Name and contact" if key=="Header" else key)
            field = html.TEXTAREA()
            field.value = text
            field.attrs["data-heading"] = key
            field.style.height = "82px"
            field.bind("input", mark_rows)
            label <= field
            d["rows"] <= label
    d["apply"].disabled = True


def mark_rows(event):
    d["apply"].disabled = False
    dirty(event)
    d["message"].text = "Edited rows will be applied when you analyze."


def apply_rows(event=None):
    lines = []
    for field in d["rows"].select("textarea"):
        title = field.attrs["data-heading"]
        if field.value.strip():
            if title != "Header":
                lines.append(title)
            lines.append(field.value.strip())
    d["resume"].value = "\n".join(lines)
    d["apply"].disabled = True
    d["filename"].text = "Edited text"
    d["message"].text = "Updated. Analyze again to review your changes."


def show(event=None):
    d["message"].text = ""
    d["report"].hidden = True
    d["status"].text = "Ready to review"
    try:
        if not d["resume"].value.strip():
            raise ValueError("Upload a résumé or paste its text first. Add a job description for the full score.")
        result = analyze(d["job"].value.strip() or ".", d["resume"].value, d["extra"].value)
    except ValueError as error:
        d["message"].text = str(error)
        return
    parts, checks, kp, basics = review(d["resume"].value, result)
    d["ats"].text = str(kp + basics) if kp is not None else "—"
    d["ring"].style.setProperty("--fill", str(kp + basics if kp is not None else 0) + "%")
    d["points"].text = f"{kp}/60 keywords + {basics}/40 résumé checks" if kp is not None else f"{basics}/40 résumé checks · add job skills for a full score"
    d["checks"].clear()
    d["tips"].clear()
    d["fields"].clear()
    for name, content in parts.items():
        if content:
            row = html.DETAILS()
            row <= html.SUMMARY(name)
            body = html.P()
            body.text = content
            row <= body
            d["fields"] <= row
    for title, passed, weight, advice in checks:
        row = html.DIV(Class="check")
        row <= html.SPAN(("✓  " if passed else "○  ") + title)
        row <= html.B(f"{weight if passed else 0}/{weight}")
        d["checks"] <= row
        if not passed:
            d["tips"] <= html.LI(advice)
    if all(item[1] for item in checks):
        d["tips"] <= html.LI("Check that each bullet describes your contribution and that all numbers are accurate.")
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
        tip = "Paste a job description with recognizable skills or add its terms under Extra keywords. You can still review the résumé checks below."
    elif result["missing"]:
        tip = "Check " + result["missing"][0] + " first. If you have used it, describe a real task and its result. Otherwise, keep it as a learning goal."
    else:
        tip = "All recognized job skills appear. Review the evidence below to check that each claim is supported."
    d["tip"].text = tip
    d["report"].hidden = False
    d["status"].text = "Review complete"


def load(event=None):
    d["job"].value, d["resume"].value = examples[d["sample"].value]
    d["resume"].value = "Alex Rao | alex@example.com\nSkills: " + ["Python, Pandas, SQL, Power BI", "Python, ML, sklearn", "Python, SQL, PySpark"][d["sample"].selectedIndex] + "\nProjects\n" + d["resume"].value + "\nEducation\nB.Tech, Example University"
    d["editparts"].open = False
    d["job"].attrs["data-sample"] = d["job"].value
    d["filename"].text = "Fictional example"
    d["file"].value = ""
    d["extra"].value = ""
    show()


def dirty(event):
    d["report"].hidden = True
    d["status"].text = "Ready to review"
    d["message"].text = "Select Analyze to update your results."
    if event.target.id == "resume":
        d["filename"].text = "Edited text"
        fill_rows()


def clear(event):
    for key in ["resume", "job", "extra"]:
        d[key].value = ""
    d["report"].hidden = True
    d["status"].text = "Ready to review"
    d["proof"].clear()
    d["fields"].clear()
    d["file"].value = ""
    fill_rows()
    d["filename"].text = "No file selected"
    d["message"].text = "Ready for your own text."
    d["job"].focus()


for key in ["job", "resume", "extra"]:
    d[key].bind("input", dirty)
d["apply"].bind("click", apply_rows)
def refresh(event):
    if not d["apply"].disabled:
        apply_rows()
    show()
    if not d["report"].hidden and window.innerWidth < 850:
        d["report"].scrollIntoView()
d["go"].bind("click", refresh)

d["load"].bind("click", load)
d["clear"].bind("click", clear)
d["dictionary"].text = " · ".join(sorted(SKILLS))
load()
d["controls"].disabled = False
