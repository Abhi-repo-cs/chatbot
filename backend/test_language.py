from ai_pipeline.language_detector import detect_language

text = "நூலகம் எங்கே?"

lang = detect_language(text)

print("Detected language:", lang)