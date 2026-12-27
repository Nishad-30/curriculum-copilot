"""Answers credit totals and comparisons from courses.db. Returns None for anything else."""
import re, sqlite3

NUM = {"i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6, "vii": 7, "viii": 8}
NUM.update({str(n): n for n in range(1, 9)})
ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
YEARS = {"first": (1, 2), "second": (3, 4), "third": (5, 6), "fourth": (7, 8), "final": (7, 8)}
TOKEN = r"(?:viii|vii|vi|iv|v|iii|ii|i|[1-8])\b"
# Category credits from the structure table, PDF page 15
CATEGORIES = {"humanities": 15, "basic science": 23, "engineering science": 22,
              "program core": 54, "professional elective": 18, "open elective": 15}

def query(sql, args=()):
    with sqlite3.connect("courses.db") as db:
        return db.execute(sql, args).fetchall()

def semester_totals():
    return dict(query("SELECT semester, SUM(credits) FROM courses GROUP BY semester"))

def sources(sems):
    pages = {}
    for s in sems:
        page = query("SELECT pdf_page FROM courses WHERE semester = ? LIMIT 1", (s,))[0][0]
        pages.setdefault(page, []).append(s)
    return [(p, "Semester table(s): " + ", ".join(ROMAN[s] for s in v)) for p, v in sorted(pages.items())]

def route(question):
    q = question.lower()
    if "credit" not in q:
        return None

    cats = [c for c in CATEGORIES if c in q]
    if len(cats) == 2 and re.search(r"\b(more|fewer|less|difference)\b", q):
        a, b = sorted(cats, key=CATEGORIES.get, reverse=True)
        return (f"{a.title()} carries more: {CATEGORIES[a]} credits against {CATEGORIES[b]} "
                f"for {b.title()}, a difference of {CATEGORIES[a] - CATEGORIES[b]}."), [(15, "Category credit table")]

    # A question naming a specific course is left to RAG
    for (title,) in query("SELECT DISTINCT title FROM courses"):
        name = title.lower().split(" (")[0]
        if not name.startswith(("professional elective", "open elective")) and re.search(rf"\b{re.escape(name)}\b", q):
            return None

    totals = semester_totals()
    if re.search(r"\bwhich semester\b", q) and re.search(r"\b(most|highest|maximum|least|fewest|lowest|minimum)\b", q):
        pick = min if re.search(r"\b(least|fewest|lowest|minimum)\b", q) else max
        best = pick(totals, key=totals.get)
        return f"Semester {ROMAN[best]}, with {totals[best]:g} credits.", sources([best])

    sems = []
    for m in re.finditer(rf"\bsem(?:ester)?s?\s+({TOKEN}(?:\s*(?:,|and|&|\+)\s*{TOKEN})*)", q):
        sems += [NUM[t] for t in re.findall(TOKEN, m.group(1))]
    for word, pair in YEARS.items():
        if re.search(rf"\b{word}[ -]year\b", q):
            sems += pair
    sems = list(dict.fromkeys(sems))
    if not sems or not re.search(r"\b(total|combined|together|more|fewer|less|difference|how many|number of)\b", q):
        return None

    parts = ", ".join(f"Semester {ROMAN[s]}: {totals[s]:g}" for s in sems)
    if len(sems) == 2 and re.search(r"\b(more|fewer|less|difference)\b", q):
        a, b = sorted(sems, key=totals.get, reverse=True)
        return (f"Semester {ROMAN[a]} has {totals[a] - totals[b]:g} more credits than "
                f"Semester {ROMAN[b]} ({parts})."), sources(sems)
    return f"Total: {sum(totals[s] for s in sems):g} credits ({parts}).", sources(sems)
