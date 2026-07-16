from pydantic import BaseModel


class SaleOut(BaseModel):
    id: int
    ebook_id: int
    value: float

    class Config:
        from_attributes = True