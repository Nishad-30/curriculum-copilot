"""python evaluate.py results_after.csv --sql   (leave out --sql for plain RAG)"""
import csv, sys, time

if "--sql" in sys.argv:
    from assistant import ask
else:
    from rag import ask

with open("questions.csv", newline="", encoding="utf-8-sig") as f:
    questions = list(csv.DictReader(f))

with open(sys.argv[1], "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["type", "question", "expected", "answer", "retrieved_pdf_pages",
                "seconds", "correct (1/0)", "made_up (1/0)"])
    for i, q in enumerate(questions, 1):
        start = time.time()
        answer, sources = ask(q["question"])
        secs = round(time.time() - start, 1)
        pages = " ".join(str(page) for page, _ in sources)
        w.writerow([q["type"], q["question"], q["expected"], answer, pages, secs, "", ""])
        f.flush()
        print(f"{i}/{len(questions)} done in {secs}s")
