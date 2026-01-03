from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3

from google import genai
from google.genai import types

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client  = genai.Client(api_key=GEMINI_API_KEY)


def get_gemini_response(question, system_information):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=system_information
        )

    )
    return response.text

# function to retrieve query from the db.
def read_sql_query(sql,db):
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    data =cursor.execute(sql).fetchall()
    for row in data:
        print(row)

    cursor.close()
    connection.close()

    return data


# Define your prompt
prompt = ["""
You are an expert in converting English questions to sql query!
The database name is STUDENT and the following columns are present:
NAME, CLASS, SECTION.
---
Example:
How many entries are there in the database?
Response:
SELECT COUNT(*) FROM student;

Note: The query should not have quotes at the ends.
"""
]
st.set_page_config(page_title="SQL Query Generator", page_icon=":guardsman:")
st.header("SQL Query Generator")
question = st.text_input("Enter your question", key = "input")
submit = st.button("Submit")

if submit:
    response = get_gemini_response(question, prompt[0])
    st.subheader("SQL Query:")
    for row in response.split("\n"):
        st.write(row)
    response = read_sql_query(response, "student.db")
    print(response)
    st.subheader("Reponse:")
    for row in response:
        st.write(row)
