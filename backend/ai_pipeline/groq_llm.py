from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def ask_llm(history, context):

    messages = [
        {
            "role": "system",
            "content": f"You are a helpful campus assistant. Use the context to answer questions.\n\nContext:\n{context}"
        }
    ] + history


    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    return response.choices[0].message.content

def ask_llm(context, question):

    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {question}

    Give a clear and short answer.
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print("Groq error:", e)
        return None