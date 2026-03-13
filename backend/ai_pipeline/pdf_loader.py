from pypdf import PdfReader

def load_pdfs(folder):

    texts = []

    import os

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            reader = PdfReader(os.path.join(folder, file))

            for page in reader.pages:
                text = page.extract_text()

                if text:
                    texts.append(text)

    return texts

def chunk_text(texts, chunk_size=300):

    chunks = []

    for text in texts:

        words = text.split()

        for i in range(0, len(words), chunk_size):

            chunk = " ".join(words[i:i+chunk_size])

            chunks.append(chunk)

    return chunks