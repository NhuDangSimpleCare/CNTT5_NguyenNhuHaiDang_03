from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models.models_books import BookModel
from models.models_categories import CategoryModel
from schemas.schemas import ApiResponse, BookCreate, BookResponse, CategoryResponse
from services.services import create_book, delete_category, get_book_by_code, get_books, get_category_by_id


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Bookstore Management", lifespan=lifespan)


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "error": str(exc.detail),
            "message": str(exc.detail),
            "data": None,
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "statusCode": status.HTTP_422_UNPROCESSABLE_ENTITY,
            "error": "Validation Error",
            "message": "Dữ liệu đầu vào không hợp lệ",
            "data": exc.errors(),
        },
    )


@app.get("/books", response_model=ApiResponse[list[BookResponse]])
def list_books(db: Session = Depends(get_db)):
    return {
        "statusCode": status.HTTP_200_OK,
        "error": None,
        "message": "Lấy danh sách sách thành công",
        "data": get_books(db),
    }


@app.post("/books", status_code=status.HTTP_201_CREATED, response_model=ApiResponse[BookResponse])
def add_book(book_data: BookCreate, db: Session = Depends(get_db)):
    if not get_category_by_id(db, book_data.category_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy thể loại")
    if get_book_by_code(db, book_data.book_code):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Mã sách đã tồn tại")
    return {
        "statusCode": status.HTTP_201_CREATED,
        "error": None,
        "message": "Thêm sách thành công",
        "data": create_book(db, book_data),
    }


@app.delete("/categories/{category_id}", response_model=ApiResponse[CategoryResponse])
def remove_category(category_id: int, db: Session = Depends(get_db)):
    category = get_category_by_id(db, category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy thể loại")
    if category.books:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Không thể xóa thể loại đang có sách")
    category_data = CategoryResponse.model_validate(category)
    delete_category(db, category)
    return {
        "statusCode": status.HTTP_200_OK,
        "error": None,
        "message": "Xóa thể loại thành công",
        "data": category_data,
    }
