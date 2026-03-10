import re
import requests
from core.gemini_client import ask_gemini


def find_unsubscribe_link(body):

    prompt = f"""
Find the unsubscribe link in this email.

Return ONLY the url.

Email:
{body}
"""

    return ask_gemini(prompt)


def unsubscribe(url):
    try:
        requests.get(url, timeout=10)
        return True
    except:
        return False