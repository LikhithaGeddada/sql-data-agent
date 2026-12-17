import sqlite3
import pandas as pd
import streamlit as st
from groq import Groq

schema = "students(id INTEGER, name TEXT, branch TEXT, attendance REAL)"

st.title("SQL Data Agent")
question = st.text_input("Ask a question about students")

if question:
    response = Groq().chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content":
                f"You write SQLite queries. Table: {schema}. "
                "Reply with only one SELECT query. No explanation, no markdown."},
            {"role": "user", "content": question},
        ],
    )
    sql = response.choices[0].message.content.strip()
    st.code(sql, language="sql")

    if not sql.lower().startswith("select"):
        st.error("Only SELECT queries are allowed.")
    else:
        conn = sqlite3.connect("file:college.db?mode=ro", uri=True)
        try:
            df = pd.read_sql_query(sql, conn)
            st.dataframe(df)
            if len(df.columns) == 2 and pd.api.types.is_numeric_dtype(df.iloc[:, 1]):
                st.bar_chart(df, x=df.columns[0], y=df.columns[1])
        except Exception as e:
            st.error(f"Query failed: {e}")
        finally:
            conn.close()