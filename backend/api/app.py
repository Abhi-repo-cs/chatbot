from flask import Flask, request, jsonify
from flask_cors import CORS

from ai_pipeline.groq_llm import ask_llm
from vector_db.faiss_index import create_index, search_question
from ai_pipeline.language_detector import detect_language
from ai_pipeline.translator import Translator


app = Flask(__name__)
CORS(app)

print("Loading knowledge base...")

index, faq_data, doc_chunks, threshold = create_index()

translator = Translator()

print("Chatbot ready")


# Conversation memory storage
conversation_memory = {}


@app.route("/")
def home():
    return "Campus Chatbot Backend Running"


@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data.get("message")
    session_id = data.get("session_id", "default")

    if not user_message:
        return jsonify({"answer": "No message received"})


    # Detect language
    lang = detect_language(user_message)


    # Retrieve conversation history
    history = conversation_memory.get(session_id, [])


    # Search FAISS knowledge
    result = search_question(user_message, index, faq_data, doc_chunks)

    context = result["context"]
    source = result["source"]


    # Add user message to history
    history.append({
        "role": "user",
        "content": user_message
    })


    # Ask LLM using history + context
    answer = ask_llm(history, context)


    # Fallback if LLM fails
    if not answer:
        answer = context
        source = "Campus FAQ"


    # Save assistant response
    history.append({
        "role": "assistant",
        "content": answer
    })


    # Limit memory to last 6 messages
    if len(history) > 6:
        history = history[-6:]


    # Update memory
    conversation_memory[session_id] = history


    # Translate answer if needed
    if lang != "en":
        try:
            answer = translator.translate(answer)
        except:
            pass


    return jsonify({
        "question": user_message,
        "answer": answer,
        "source": source,
        "language": lang
    })

@app.route("/reset", methods=["POST"])
def reset():
    session_id = request.json.get("session_id")
    conversation_memory.pop(session_id, None)
    return jsonify({"status":"memory cleared"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)