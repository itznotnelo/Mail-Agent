from integrations.mail_client import fetch_unread
from db.database import SessionLocal, engine
from db.models import Email, Base


def clean_inbox():
	# Ensure tables exist for demo purposes
	Base.metadata.create_all(bind=engine)
	emails = fetch_unread()
	db = SessionLocal()
	for e in emails:
		email = Email(subject=e.get("subject"), body=e.get("body"))
		db.add(email)
	db.commit()
	db.close()
	return len(emails)

