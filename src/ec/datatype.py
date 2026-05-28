from pydantic import BaseModel, Field


class SearchItem(BaseModel):
    item_name: str
    shop_name: str
    price: int
    n_review: int
    review_average: float
    url: str


class SearchResult(BaseModel):
    is_error: bool = Field(default=False)
    error_message: str = Field(default="")
    items: list[SearchItem] = Field(default_factory=list)
