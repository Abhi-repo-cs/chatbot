from langdetect import detect

def detect_language(text):
    try:
        language = detect(text)

        # fallback if weird language detected
        if language not in ["en", "hi", "ta"]:
            language = "en"

        return language

    except:
        return "en"