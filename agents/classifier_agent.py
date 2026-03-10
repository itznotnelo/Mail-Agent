from core.gemini_client import ask_gemini

def classify_email(subject, sender, body):

    prompt = f"""
Classify this email.

Return JSON only.

categories:
important
newsletter
marketing
receipt
spam
social

Email:
subject: {subject}
sender: {sender}
body: {body}
"""

    return ask_gemini(prompt)