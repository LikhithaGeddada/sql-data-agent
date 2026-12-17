from groq import Groq

client = Groq()  # GROQ_API_KEY ni automatic ga teesukuntundi

schema = "students(id INTEGER, name TEXT, branch TEXT, attendance REAL)"
question = input("Your question: ")

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content":
            f"You write SQLite queries. Table: {schema}. "
            "Reply with only one SELECT query. No explanation, no markdown."},
        {"role": "user", "content": question},
    ],
)

print(response.choices[0].message.content)