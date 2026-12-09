import requests
import streamlit as st
import os

def query_llm(prompt):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key: 
        try: 
            api_key = st.secrets['GROQ_API_KEY']
        except Exception:
            raise ValueError("GROQ_API_KEY is not configured")

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"
        },
        json={
            "model": "openai/gpt-oss-120b",
            "messages": [{"role": "user", "content": prompt}]
        },
        timeout=60
    )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]



    





