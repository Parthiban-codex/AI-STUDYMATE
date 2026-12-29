# AI StudyMate

AI StudyMate is a web application that helps students learn from their own PDF study materials.

## Objectives
- Provide accurate, source-backed answers from uploaded PDFs
- Explain difficult concepts in simple words with examples and summaries
- Improve students' learning efficiency and exam preparation

## Day 1 progress
- Project setup with `.env` and `.gitignore`
- Gemini API test (`test.py`)
- Streamlit PDF upload with page-wise text extraction (`app.py`)

## Planned features
- Source-backed Q&A with file name and page number
- Explanations and summaries
- Quizzes and flashcards
- Learning progress tracking (scores and weak topics)
- Clear "not available" reply when the PDF has no answer

## Technologies
Python, Streamlit, PyMuPDF, Gemini API. Planned: Sentence Transformers, ChromaDB, SQLite.

## How to run (Windows)
```powershell
py -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```
Create a `.env` file with `GEMINI_API_KEY=your_key`, then:
```powershell
python test.py
python -m streamlit run app.py
```

## Developed by
Parthiban M
