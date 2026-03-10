from agents.classifier_agent import classify_email
from services.unsubscribe_service import process_unsubscribe


def process_email(email):

    category = classify_email(
        email.subject,
        email.sender,
        email.body
    )

    if category == "newsletter":
        process_unsubscribe(email)
        email.archive()

    elif category == "marketing":
        process_unsubscribe(email)
        email.archive()

    elif category == "spam":
        email.delete()

    elif category == "receipt":
        pass

    elif category == "important":
        pass