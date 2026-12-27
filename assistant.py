"""SQL first for credit totals and comparisons, plain RAG for everything else."""
import rag
from sql_route import route

def ask(question):
    return route(question) or rag.ask(question)
