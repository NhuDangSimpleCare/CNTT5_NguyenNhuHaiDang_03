from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class CategoryModel(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    books = relationship("BookModel", back_populates="category")
