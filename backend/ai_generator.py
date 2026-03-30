def generate_questions(text):
    # Simple logic (no AI for now)
    
    sentences = text.split(".")
    
    questions = []

    for i, s in enumerate(sentences[:5]):
        if len(s.strip()) > 10:
            questions.append(f"Q{i+1}. Explain: {s.strip()}?")

    return questions