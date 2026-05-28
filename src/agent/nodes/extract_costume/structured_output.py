import operator
from typing import Annotated
from pydantic import BaseModel, Field


class Costume(BaseModel):
    name: str = Field(description="衣装の名前")
    color: str = Field(description="衣装の色")
    descriptions: Annotated[list[str], operator.add] = Field(default_factory=list, description="衣装の説明")


class Outfit(BaseModel):
    costumes: Annotated[list[Costume], operator.add] = Field(default_factory=list, description="服装")
