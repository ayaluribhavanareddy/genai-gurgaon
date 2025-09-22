import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.title("📚 Paper Chat (RAG)")
token = st.text_input("Paste JWT Token")
paper_id = st.number_input("Paper ID", min_value=1, value=1)
query = st.text_area("Your question")

if st.button("Ask"):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API}/chat/{paper_id}", json={"query": query}, headers=headers)
    if r.ok:
        data = r.json()
        st.subheader("Answer")
        st.write(data["answer"])
        st.subheader("Sources")
        for s in data["sources"]:
            st.write(f"Chunk {s['chunk_id']}: {s['text']}")
        st.success(f"Remaining Points: {data['remaining_points']}")
    else:
        st.error(r.text)
