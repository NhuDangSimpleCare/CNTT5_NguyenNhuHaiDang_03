from sqlalchemy.orm import Session, joinedload

from models.models_books import BookModel
from models.models_categories import CategoryModel
from schemas.schemas import BookCreate


def get_books(db: Session) -> list[BookModel]:
    return db.query(BookModel).options(joinedload(BookModel.category)).all()


def get_category_by_id(db: Session, category_id: int) -> CategoryModel | None:
    return db.query(CategoryModel).filter(CategoryModel.id == category_id).first()


def get_book_by_code(db: Session, book_code: str) -> BookModel | None:
    return db.query(BookModel).filter(BookModel.book_code == book_code).first()


def create_book(db: Session, book_data: BookCreate) -> BookModel:
    book = BookModel(**book_data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return db.query(BookModel).options(joinedload(BookModel.category)).filter(BookModel.id == book.id).first()


def delete_category(db: Session, category: CategoryModel) -> None:
    db.delete(category)
    db.commit()
