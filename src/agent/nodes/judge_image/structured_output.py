from pydantic import BaseModel, Field


class JudgeImageCategory(BaseModel):
    is_outfit: bool = Field(default=False, description="服装かどうかの判定")
    reason: str = Field(default="", description="判定理由")
