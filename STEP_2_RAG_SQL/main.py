import sqlite3
from openai import OpenAI

openai_client = OpenAI(
    base_url = ''
    api_key = ''
)

def get_llm_response(user_query: str, prompt: str):
    
    conn = sqlite3.connect('student.db')
    cursor = conn.cursor()
    
    # Execute the user query
    cursor.execute(user_query)
    
    # Fetch all result
    results = cursor.fetchall()
    conn.close()
    return results

prompt = ["""
You convert English or Hindi questions into SQLite queries.

Table: student(NAME TEXT, AGE INT, EMAIL TEXT, COURSE TEXT, MARKS INT)

Rules:
- Output ONLY the SQL query. No explanation, no markdown, no backticks.
- Only use SELECT statements.

Examples:
Q: How many entries are present?
SELECT COUNT(*) FROM student;

Q: Tell me all students studying in Data Science course.
SELECT * FROM student WHERE COURSE = 'Data Science';

Q: Data Science mein kitne students hain?
SELECT COUNT(*) FROM student WHERE COURSE = 'Data Science';
"""]

input_query = input("Enter your")