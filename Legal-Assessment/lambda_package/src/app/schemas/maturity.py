from pydantic import BaseModel, Field, validator

class Criterion(BaseModel):
    id: str
    label: str
    levels: dict[int, str]  # keys 1..4
    keywords: list[str] = Field(default_factory=list)

    @validator("levels")
    @classmethod
    def _check_levels(cls, v):
        missing = {1,2,3,4} - set(v.keys())
        if missing:
            raise ValueError(f"levels must include 1..4, missing: {missing}")
        return v

class Category(BaseModel):
    id: str
    name: str
    criteria: list[Criterion]
    rollup: str = Field("median", regex="^(median|mean)$")

class MaturityModel(BaseModel):
    categories: list[Category]

    def index(self):
        return {c.id: c for c in self.categories}
