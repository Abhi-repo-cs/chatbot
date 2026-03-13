from vector_db.faiss_index import create_index, search_question

print("Creating FAISS index...")

index, data = create_index()

print("Index created")

query = "library enga iruku"

result = search_question(query, index, data)

print("Question:", query)
print("Answer:", result["answer"])