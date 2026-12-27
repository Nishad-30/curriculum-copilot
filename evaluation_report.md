# Evaluation

Setup: RedmiBook 15 Pro, Intel i5-11300H, 8 GB RAM, Windows. Granite 4.2 3B in Ollama, `think="low"`.

## Before and after

Change: retrieval method. Credit totals and comparisons go to an SQLite lookup; everything else uses the same RAG.

| Measure | Before (plain RAG) | After (SQL + RAG) |
|---|---|---|
| Accuracy | 17/25 (68%) | TODO |
| Easy / hard / not in document | 9/10, 3/10, 5/5 | TODO |
| Average response time | 38.8 s | TODO |
| Median response time | 36.3 s | TODO |
| Made something up | 1/25 (4%) | TODO |
| Peak memory | TODO | same model; SQLite adds very little |

The SQL route was designed after seeing the baseline failures, so the "after" score on these 25 questions is likely to be optimistic.

## Three worst failures (before)

1. **Confident wrong total.** Asked which semester has the most credits, it answered 23.5. The answer is Semester III with 27.5. Cause: a few retrieved chunks cannot compare all eight semesters. Fix: SQL lookup (done in this change).
2. **Simple sums refused.** First-year credits and Semesters VII plus VIII returned "Not found" although the numbers are in the document. Fix: SQL lookup (done in this change).
3. **Contradiction in the document missed.** It placed the Independent Project in Semester III without saying the semester table says IV. Fix next: record conflicting values with both page numbers and show both.

## Also next
- Split text by course, with code and title on each chunk, so core Machine Learning is not confused with electives.
- Test newly worded questions that were not used to design the SQL route.

Grading was AI-assisted and checked by me. TODO: keep this line only after checking.
