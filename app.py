import sqlite3
import pandas as pd
import streamlit as st
from groq import Groq

st.title("SQL Data Agent")

file = st.sidebar.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])
if file:
    read = pd.read_csv if file.name.lower().endswith(".csv") else pd.read_excel
    data, table = read(file), "data"
else:
    with sqlite3.connect("college.db") as src:
        data, table = pd.read_sql_query("SELECT * FROM students", src), "students"

conn = sqlite3.connect(":memory:")  # temporary copy
data.to_sql(table, conn, index=False)
schema = f"{table}({', '.join(f'{c} {t}' for c, t in data.dtypes.items())})"

with st.expander("Data preview"):
    st.dataframe(data.head())

def set_question(q):
    st.session_state.q = q

examples = (["show first 10 rows", "count total rows"] if file else
            ["average attendance by branch", "students below 75 attendance"])
for col, ex in zip(st.columns(2), examples):
    col.button(ex, on_click=set_question, args=(ex,))

question = st.text_input("Ask a question", key="q")

@st.cache_data
def get_sql(question, schema):
    response = Groq().chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content":
                f"You write SQLite queries. Table: {schema}. "
                "Put column names in double quotes. "
                "Reply with only one SELECT query. No explanation, no markdown."},
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content.strip()

history = st.session_state.setdefault("history", [])

if question:
    try:
        sql = get_sql(question, schema)
        st.code(sql, language="sql")
        if not sql.lower().startswith("select"):
            st.error("Only SELECT queries are allowed.")
        else:
            df = pd.read_sql_query(sql, conn)
            st.dataframe(df)
            st.download_button("Download result", df.to_csv(index=False), "result.csv")
            if question not in history:
                history.append(question)

            numbers = df.select_dtypes("number").columns
            if len(df.columns) > 1 and len(numbers) > 0:
                kind = st.selectbox("Chart type", ["Bar", "Line", "Area"])
                x = st.selectbox("X axis", df.columns)
                y = st.selectbox("Y axis", numbers)
                if x != y:
                    charts = {"Bar": st.bar_chart, "Line": st.line_chart,
                              "Area": st.area_chart}
                    charts[kind](df, x=x, y=y)
    except Exception as e:
        st.error(f"Something went wrong: {e}")

st.sidebar.subheader("History")
for q in reversed(history):
    st.sidebar.write(q)