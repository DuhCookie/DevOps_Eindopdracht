from pydantic import BaseModel

class Director(BaseModel):
    director_id: int
    name: str