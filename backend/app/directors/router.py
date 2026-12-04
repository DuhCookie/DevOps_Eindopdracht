from fastapi import APIRouter
from app.directors.schemas import Director
from app.directors.service import directors, find_director_by_id

router = APIRouter(prefix= "/directors")

@router.get("")
def get_directors():
    return directors

@router.get("/{director_id}")
def get_director(director_id: int):
    director = find_director_by_id(director_id)

    if director is None:
        return {"message": "Director not found."}
    else:
        return director

@router.post("")
def create_director(director: Director):
    if find_director_by_id(director.director_id):
        return {"message": "Director ID already exists."}
    else:
        directors.append(director)
        return {"message": "Director added.", "director": director}

@router.put("/{director_id}")
def update_director(director_id: int, director: Director):
    existing_director = find_director_by_id(director_id)

    if existing_director is None:
        return {"message": "Director not found."}

    directors.remove(existing_director)
    directors.append(director)
    return {"message": "Director updated.", "director": director}

@router.delete("/{director_id}")
def delete_director(director_id: int):
    director = find_director_by_id(director_id)

    if director is None:
        return {"message": "Director not found."}

    directors.remove(director)

    return {"message": "Director deleted.", "director": director}