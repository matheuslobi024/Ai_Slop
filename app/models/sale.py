from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Sale(Base):

    __tablename__ = "sales"

    id = Column(Integer, primary_key=True)

    ebook_id = Column(Integer, ForeignKey("ebooks.id"))

    value = Column(Float)

    created_at = Column(DateTime(timezone=True), server_default=func.now())