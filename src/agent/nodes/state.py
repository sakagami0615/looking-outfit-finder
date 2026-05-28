import operator
from typing import Annotated
from pydantic import BaseModel, Field

from src.agent.nodes.extract_costume.structured_output import Costume


class State(BaseModel):
    base64_image: str = Field(description="base64エンコードした入力画像")
    outfit_judgement: bool = Field(default=False, description="服装かどうかの判定")
    outfit_judgement_result: str = Field(default="", description="判定理由")
    extract_costumes: Annotated[list[Costume], operator.add] = Field(default_factory=list, description="服装")
    final_answer: str = Field(default="", description="最終的な回答")
