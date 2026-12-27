import time
import streamlit as st
from assistant import ask

st.title("Curriculum Copilot")
st.caption("AICTE AI & Data Science curriculum, answered by a local model")

question = st.text_input("Ask about the curriculum", max_chars=300)
if question:
    start = time.time()
    with st.spinner("Thinking..."):
        answer, sources = ask(question)
    st.write(answer)
    st.caption(f"Answered in {time.time() - start:.1f} s")
    for page, text in sources:
        with st.expander(f"Retrieved passage: PDF page {page}"):
            st.text(text)
