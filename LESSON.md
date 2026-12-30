
## 01 · SkillMatch • start with three words


Imagine a job asks for Python, SQL and Excel. You have written Python and SQL on your résumé. Which skill is absent? You can see Excel is missing by comparing the lists. Our program repeats that simple idea for longer text.


### What do we mean by a keyword?


A keyword is a word or phrase we want to find. Python is one word. Power BI is one skill even though it has two words. A résumé is your summary of relevant experience. A job description explains what the employer wants. Our app compares the words in those two documents.


### What will we build first?


Open VS Code and create practice.py in a practice folder. Type the next example yourself. Save it. Open Terminal in that folder and run python practice.py. A terminal is a place to give instructions to your computer.

    job = {"Python", "SQL", "Excel"}
    resume = {"Python", "SQL", "Git"}
    matched = job & resume
    missing = job - resume
    extra = resume - job
    print(sorted(matched))
    print(sorted(missing))
    print(sorted(extra))

The equals sign stores a value under a name. The quotation marks identify text. The braces here create sets. A set is a collection in which each value occurs only once. A set has no guaranteed display order, so sorted gives a predictable list.


- Expression — Read it aloud — Result


- job & resume — In both groups — Python and SQL


- job - resume — In the job only — Excel


- resume - job — In the résumé only — Git


> Try before reading on   •   Add Excel to the fictional résumé. How many skills match now? What if you add Excel twice? A set will count it once.


### How do I calculate coverage?

    if job:
        score = round(100 * len(matched) / len(job), 1)
        print(score)
    else:
        print("No recognized job skills")

len counts items. We matched two of three. Multiply 100 by 2 and divide by 3 to get 66.666... The 1 in round asks for one decimal place, giving 66.7%. The if checks the job set has at least one entry. The else path avoids dividing by zero.


## 02 · Walk through the real dashboard


![Example](overview.png)


### Why do we need more than the first little program?


People paste sentences, use punctuation, change capitalization and shorten names. A direct comparison of two lists cannot tell that PowerBI and Power BI are intended to mean the same thing. We need rules for finding the skills before we compare them.


### What do I do in the demo?


Choose Data analyst and click Load example. Look for six skills on the job side. Python, SQL, Pandas and Power BI are in both texts. Excel and Statistics occur only in the job. Git occurs only in the résumé. Four matches divided by six job skills gives 66.7%. Git cannot increase this score.


> Experiment   •   In the fictional example only, add “Created a report in Excel.” Click Analyze. You now have five of six, or 83.3%. Add Excel again and check that the result stays the same. On your own résumé, include only skills you actually used.


### What happens if the job asks for Kubernetes?


The program starts with a vocabulary, a list of skills it knows. Kubernetes is not in the starting list. Type it into Extra keywords to teach the current comparison that term. The text must also appear in the job for it to count toward the denominator. Extra keywords never add skills to your résumé.


## 03 · Read the Python one step at a time


### What is a function?


A function is a named group of instructions. def starts its definition. A parameter is the input name inside the definition. An argument is the value supplied when you call it. return gives back a result for the next step. print only displays a value.

    def clean(text):
        return text.lower()
    
    print(clean("PYTHON"))

text is the parameter. "PYTHON" is the argument. lower makes a lowercase copy, so you see python. The real normalize function goes further. Normalizing means putting text in a consistent form before comparing it.


### How does normalize work?

    chars = []
    for char in text.lower():
        if char.isalnum() or char in "+#":
            chars.append(char)
        else:
            chars.append(" ")

This fragment runs inside normalize. A list, written with square brackets, keeps items in order. A for loop visits each character. isalnum checks for a letter or digit. We also keep plus and hash so C++ and C# stay different. append adds one item to the list. Other characters become spaces.

    return " ".join("".join(chars).split())

Read from the inside. The first join combines the characters. split separates words and ignores repeated spaces. The outer join puts one space between words. For the input “Python,   SQL!” the output is “python sql”. This is one basic form of text processing.


### Why does Java not match JavaScript?

    print("java" in "javascript")
    print(" java " in " javascript ")

The first line prints True because the smaller text occurs inside the larger text. The second prints False. The actual code adds spaces around the cleaned sentence and search phrase. They act as word boundaries. SQL and SQLite, and Git and GitHub, also stay separate.


### What are dictionaries and aliases?


A dictionary stores values under keys. An alias is another spelling or short name for the same thing. Our lookup uses cleaned spellings as keys and one display name as the value.

    lookup = {"ml": "Machine Learning", "machine learning": "Machine Learning"}
    print(lookup["ml"])

Both entries point to the same name. vocabulary builds that mapping from SKILLS. It adds extra terms only if their cleaned spellings are new. The example model does not learn from previous visitors. It follows a list of rules.


## 04 · Evidence and the work behind each click


![Example](evidence.png)


### What happens after I click Analyze?


1. The frontend is the screen you see. HTML describes boxes and buttons. CSS controls colours, fonts and spacing. ui.py connects the Analyze button to show. A click is called an event. A function that responds to it is an event handler.


2. show reads the three fields and calls analyze. If the résumé is blank, the program raises ValueError. This is a message from Python that an input is unacceptable. The screen catches it, displays a helpful prompt and hides the previous result.


3. vocabulary builds the lookup. find_skills goes through the job text one line at a time, then does the same for the résumé. For each line it checks the known phrases. This is a nested loop, one loop running inside another.


4. The first time a phrase matches, the program stores the original line under the standard skill name. It keeps the unmodified line so you can check the wording. Repeating a skill does not replace the first example or increase the score.


5. analyze compares the dictionary keys as sets, calculates coverage and returns a dictionary of results. show updates the progress bar, lists and expandable evidence. Editing the text hides stale results until you click Analyze again.


### What runs on a server?


A server is a computer program that responds to requests. GitHub Pages sends the website files. Brython is a tool that runs Python in your browser. Your browser performs this comparison. There is no remote Python service receiving your résumé, no user account and no database of past comparisons. The app does not upload your pasted text. Avoid personal details and shared devices anyway.


### How do edits reach the public app?


build.py reads analyzer.py, ui.py and layout.html and writes docs/index.html. This is the build step. When that output is pushed to the configured GitHub branch, GitHub Pages publishes the docs folder. The demo works independently of the developer’s laptop.


## 05 · How the upload and ATS review work


### What is an applicant tracking system?


Employers use an applicant tracking system, or ATS, to manage applications. Each employer can choose different rules. SkillMatch gives you a practice checklist. It cannot tell you whether an employer will shortlist you.


### How do I upload a résumé?


Select a text-based PDF, DOCX or TXT file up to 5 MB. PDFs can contain up to 12 pages. The app accepts at most 30,000 extracted characters. A scanned picture needs optical character recognition (OCR), a separate process that converts an image of words into text.


Python runs the analysis. Browser file handling uses JavaScript with PDF.js for PDFs and fflate to open the compressed DOCX contents. TXT files are read directly. The app reads the document in the current browser tab and copies text into an editable box. No file is sent to a résumé analysis server.


### What happens to the rows?


sections() reads each line. A recognized heading such as Education starts a group. The following lines belong to that group until another recognized heading appears. Text before the first heading goes in the contact row. Check the order, especially if the original uses columns or tables. Edit either the full text or the detected rows. Applying the rows rebuilds the text using standard headings.


### How do I calculate the score by hand?


- Check — Available points


- Keywords — 60 × matched skills ÷ recognized job skills, rounded


- Email — 5 for an email-like string


- Skills — 5 for a recognized section with content


- Education — 5 for a recognized section with content


- Experience or projects — 10 for a recognized section with content


- Action verb — 5 for a work or project line beginning with a known verb


- Scale — 10 for a number with a recognized unit or percent sign


In the data analyst example, four of six skills earn 40 of 60 points. The résumé earns 30 of 40 because the projects lack a recognized measure of scale. The estimated total is 70 out of 100. The separate keyword coverage is 66.7%. These two numbers answer different questions.


> Try it   •   For the fictional example, replace “Analyzed monthly sales” with “Analyzed 250 records”. Notice the change in points. For a real résumé use only verified results. If the job is blank, the app reports only the checks out of 40.


### What do these rules miss?


A heading in an unfamiliar style can go undetected. A number does not prove impact and an email-like string does not guarantee deliverability. A simple text reader cannot judge typography, hiring decisions or whether a claim is true. Correct errors in the extracted text and verify the suggestions yourself.


## 06 · Testing and interview practice


### How do you know it works?


A test compares what you expect with what the program actually returns. We ran fifteen Python tests. They cover cleaning, partial scores, whole words, aliases, repeated words, empty fields, unknown skills, custom terms, C++ versus C#, first-line evidence and a known limitation with negative sentences.


- Input or case — Expected behaviour


- SQL asked, Python supplied — 0% because a known job skill is absent.


- Only an unknown keyword asked — N/A because there is no recognized skill to divide by.


- SQL, SQL, Python vs SQL — 50% because the job contains two different skills.


- No SQL experience — SQL matches as text. Read the evidence before making a claim.


### 1. Tell me about your project.


“I built a Python tool that compares a résumé with a job description. It finds known skill names, recognizes aliases, removes repeats and shows the first sentence or line where each skill appears. The user can inspect the result instead of relying on a percentage alone.”


### 2. Why use a set instead of a list?


A list can contain the same skill ten times. A set counts it once and supports intersection and difference. Intersection means shared items. Difference means items found in the first set but absent from the second.


### 3. Why keep a dictionary if a set already removes duplicates?


A set tells us which skills appeared. A dictionary also tells us where each skill was mentioned. We keep the original matching line as its value.


### 4. Is this artificial intelligence?


It is rule-based text processing. The words are cleaned and compared with a vocabulary. No machine learning model is trained and no large language model is called. This is a useful first step toward natural language processing, which means using computers to work with human language.


### 5. Is coverage a real hiring score?


No. All recognized job keywords carry equal weight, even optional ones. The app cannot judge experience, honesty, years of work or employer preferences. It cannot reproduce an employer’s applicant tracking system, often shortened to ATS.


### 6. What does it get wrong?


“No SQL experience” contains SQL and counts as a match. This is a false positive, a match that can mislead. An unfamiliar spelling may be missed, a false negative. A phrase split across two lines may also be missed. That is why the app shows the source line and allows extra terms.


### 7. Why not simply split the text into single words?


Power BI and machine learning each contain two words. Splitting and comparing individual words could match Power without BI. The current approach checks the complete phrase inside a line.


### 8. How does the program handle missing input?


An empty required field produces a message. No recognized job skills gives None, Python’s way to represent the absence of a score. The interface displays N/A. A valid comparison that finds no matches produces a real zero.


### 9. How much work does matching take?


Suppose there are ten lines and sixty spellings. The nested loops perform up to 600 phrase checks. Each check may scan the line. With short fixed phrases, a useful estimate is O(K × N), where K is the number of spellings and N is total text length. This describes growth in work, not exact seconds. Sorting the result names costs additional time.


### 10. How would you improve accuracy?


Collect fictional job and résumé pairs. Label the correct skills by hand before running the app. Count incorrect matches and missed skills. Add tests for negative sentences and required versus preferred skills. Compare results before and after changing the rules.


### 11. What are precision and recall?


If the app finds five skills and four are correct, precision is four out of five, or 80%. If six skills really exist and it finds four correctly, recall is four out of six, or 66.7%. These numbers are a teaching example. They are not measured results for this project.


### 12. What did you automate?


The app automatically cleans text, looks up aliases, compares sets, calculates coverage and collects evidence after a click. The person still verifies the statements. The tool does not rewrite a résumé, send a job application or contact a recruiter.


## 07 · Practise before looking at the complete code


### Exercise one • do it by hand


Job skills are Python, SQL, Excel and Tableau. The résumé mentions SQL twice, Python and Git. Write four answers on paper. Which skills match? Which are missing? Which are extra? What percentage will appear?


> Answer   •   Python and SQL match. Excel and Tableau are missing. Git is extra. Two out of four gives 50%. SQL appearing twice does not change the answer.


### Exercise two • write the function


Write a function called coverage with two sets as inputs. Return None when the job set is empty. Otherwise return the percentage rounded to one decimal place. Try writing it before looking down.

    def coverage(job, resume):
        if not job:
            return None
        common = job & resume
        return round(100 * len(common) / len(job), 1)
    
    assert coverage({"Python", "SQL"}, {"SQL"}) == 50
    assert coverage(set(), {"Python"}) is None

assert means “check that this is true.” A passing check prints nothing. Change 50 to 75 to see an AssertionError. Correct it and run the example again.


### Exercise three • make a small improvement


Add "Kubernetes": ["k8s"] to SKILLS in your own local copy. Put Kubernetes in the job and k8s in the résumé. Predict the score, then rebuild the page. Add a test for that alias. The existing test_unknown uses Kubernetes, so change its fixture to another unknown term. A fixture is example data used by a test.


### How do I run it locally?


Open the project folder in VS Code. Open a PowerShell terminal there. Run the commands one by one. The first checks the program. The second rebuilds the browser page. The last starts a local preview. Visit http://127.0.0.1:8000/ and use Ctrl+C to stop it.

    python -m unittest -v
    python build.py
    python -m http.server 8000 --bind 127.0.0.1 --directory docs

The next pages contain all authored Python files. Numbers in the left margin are line numbers. Copy code from the repository to preserve spacing. The HTML layout and bundled third-party runtime are included in the ZIP.

