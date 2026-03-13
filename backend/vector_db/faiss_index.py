import os
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from ai_pipeline.pdf_loader import load_pdfs, chunk_text

import numpy as np



model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")


def create_index():

    print("Loading knowledge base...")

    with open("knowledge_base/campus_faq.json", "r", encoding="utf-8") as f:
        faq_data = json.load(f)

    questions = [item["question"] for item in faq_data]

    # Load documents
    documents = load_pdfs("documents")

    doc_chunks = chunk_text(documents)

    # Combine all searchable text
    all_text = questions + doc_chunks

    embeddings = model.encode(all_text)
    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    threshold = 5

    return index, faq_data, doc_chunks, threshold

def search_question(query, index, faq_data, doc_chunks):

    query_embedding = model.encode([query])

    D, I = index.search(query_embedding, 3)

    best_index = I[0][0]

    # FAQ result
    if best_index < len(faq_data):
        return {
            "context": faq_data[best_index]["answer"],
            "source": "Campus FAQ"
        }

    else:
        doc_index = best_index - len(faq_data)

        return {
            "context": doc_chunks[doc_index],
            "source": "College Document"
        }