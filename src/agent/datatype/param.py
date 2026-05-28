from pydantic import BaseModel, Field


class ModelParameter(BaseModel):
    name: str = Field(default="gpt-4o")
    temperature: float = Field(default=0)


class HyperParameter(BaseModel):
    model: ModelParameter = Field(default_factory=ModelParameter, description="モデルパラメータ")
