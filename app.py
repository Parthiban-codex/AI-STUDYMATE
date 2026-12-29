import fitz  # PyMuPDF
import streamlit as st

st.set_page_config(page_title="AI StudyMate - Day 1", layout="wide")
st.title("Day 1: PDF Text Extractor")
st.write("PDF upload panni, ovvoru page-oda text + page number paarkalam.")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    # Open the PDF; show a friendly message if the file is broken
    try:
        doc = fitz.open(stream=uploaded_file.getvalue(), filetype="pdf")
    except Exception:
        st.error("Indha file-a read panna mudiyala. Vera PDF try pannunga.")
        st.stop()

    st.success(f"Loaded: {uploaded_file.name} | Total pages: {len(doc)}")

    # Show each page with its page number
    for i, page in enumerate(doc, start=1):
        text = page.get_text()
        with st.expander(f"Page {i}", expanded=(i == 1)):
            if text.strip():
                st.text_area(f"Page {i} text", text, height=220, key=f"page_{i}")
            else:
                st.info("Readable text illa (scanned/image page-ah irukkalam).")
