from fastapi import HTTPException, APIRouter, status

from database import SessionDep
from schemas.books import SBook, SBookAdd
from repository import BookRepository


router = APIRouter(
    prefix="/books",
    tags=["Книги"]
)


@router.post(
    "",
    response_model=SBook,
    status_code=status.HTTP_201_CREATED
)
async def add_book(
        book: SBookAdd,
        session: SessionDep,
):
    book_model = await BookRepository.add_one(book, session)
    return book_model

@router.get("")
async def get_books(
        session: SessionDep,
):
    books = await BookRepository.find_all(session)
    return books

@router.get("/{book_id}")
async def get_book(
        book_id: int,
        session: SessionDep,
):
    book = await BookRepository.get_one_book(book_id, session)
    if not book:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Книга не найдена")
    return book

@router.put("/{book_id}")
async def update_book(
        book_id: int,
        book_data: SBookAdd,
        session: SessionDep
):
    book = await BookRepository.get_one_book(
        book_id,
        session
)
    if book:
        book.author = book_data.author
        book.title = book_data.title
        book.year = book_data.year
        book.pages = book_data.pages
        book.is_read = book_data.is_read

        session.add(book)
        await session.commit()
        await session.refresh(book)

    else:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "Книга не найдена"
    )
    return book

@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
        book_id: int,
        session: SessionDep
):
    book = await BookRepository.get_one_book(book_id, session)
    if not book:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "Книга не найдена"
    )
    await session.delete(book)
    await session.commit()
    return None