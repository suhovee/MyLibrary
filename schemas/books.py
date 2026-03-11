from  pydantic import BaseModel, Field

class SBookAdd(BaseModel): # для создания/обновления
    title: str
    author: str
    year: int
    pages: int = Field(gt=10)
    is_read: bool = False


class SBook(SBookAdd): # для возврата книг клиенту
    id: int
    model_config = {"from_attributes": True}