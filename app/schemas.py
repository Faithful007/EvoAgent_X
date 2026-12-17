from pydantic import BaseModel, Field
class Ask(BaseModel):
    question: str = Field(min_length=3, max_length=5000)
    domain: str = "engineering_safety"
    force_complex: bool = False
class Ingest(BaseModel):
    text: str = Field(min_length=20)
    source: str = "user_input"
    domain: str = "engineering_safety"
class Evolution(BaseModel):
    reason: str = "manual research iteration"
    proposed_instruction: str | None = None
    approve: bool = False
