from pydantic import BaseModel


class EbookCreate(BaseModel):
    title: str
    description: str
    category: str
    price: float


class EbookOut(BaseModel):
    id: int
    title: str
    description: str
    category: str
    price: float
    pdf: str
    cover: str

    class Config:
        from_attributes = True