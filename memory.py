"""Peak memory of Ollama and this script while answering one question (plain RAG)."""
import threading, time, psutil
from rag import ask

peak, done = 0, False

def watch():
    global peak
    while not done:
        total = 0
        for p in psutil.process_iter(["name", "memory_info"]):
            name = (p.info["name"] or "").lower()
            if ("ollama" in name or "llama" in name or p.pid == psutil.Process().pid) and p.info["memory_info"]:
                total += p.info["memory_info"].rss
        peak = max(peak, total)
        time.sleep(0.5)

t = threading.Thread(target=watch)
t.start()
ask("What topics are covered in Machine Learning?")
done = True
t.join()
print(f"Peak memory (working set): {peak / 1024**3:.2f} GB")
