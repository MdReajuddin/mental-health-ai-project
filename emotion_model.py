def detect_emotion(text):

    text = text.lower()

    if "sad" in text:
        return "Sad😔"

    if "happy" in text:
        return "Happy😄"

    if "angry" in text:
        return "Angry😡"

    if "stress" in text:
        return "Stress😰"

    return "Neutral😐"