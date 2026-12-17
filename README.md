# SQL Data Agent

Ask questions in English and get the SQL query, results and charts.

**Tech stack:** Python, Groq API, SQLite, Streamlit, pandas

## Features
- Upload CSV or Excel files
- Example question buttons
- Bar, line and area charts
- Question history and result download

**Safety:** Only SELECT queries run, on a temporary in-memory copy of the data.

## Run locally
1. pip install -r requirements.txt
2. Set the GROQ_API_KEY environment variable
3. python setup_db.py
4. streamlit run app.py

![Screenshot](screenshot.png)