from sqlalchemy import Column, Integer, String, Text, DateTime
from db.database import Base
import datetime


class Email(Base):
	__tablename__ = "emails"
	id = Column(Integer, primary_key=True, index=True)
	subject = Column(String(512))
	body = Column(Text)
	received_at = Column(DateTime, default=datetime.datetime.utcnow)
