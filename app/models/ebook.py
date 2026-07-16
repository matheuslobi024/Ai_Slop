from sqlalchemy import Column, Integer, String, Float, Text

from app.database import Base


class Ebook(Base):
    __tablename__ = "ebooks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(200), nullable=False)

    slug = Column(String(200), unique=True)

    description = Column(Text)

    category = Column(String(100))

    price = Column(Float)

    pdf = Column(String(255))

    cover = Column(String(255))