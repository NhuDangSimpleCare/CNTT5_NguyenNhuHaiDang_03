from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field, field_validator

T = TypeVar("T")


class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class BookCreate(BaseModel):
    book_code: str = Field(min_length=4, max_length=10)
    price: float = Field(gt=0)
    category_id: int

    @field_validator("book_code")
    @classmethod
    def normalize_book_code(cls, value: str) -> str:
        return value.strip().upper()


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    book_code: str
    price: float
    category: CategoryResponse


class ApiResponse(BaseModel, Generic[T]):
    statusCode: int
    error: str | None = None
    message: str
    data: T | None = None
