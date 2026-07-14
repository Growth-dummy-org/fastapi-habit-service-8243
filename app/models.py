from pydantic import BaseModel


class Habit(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
