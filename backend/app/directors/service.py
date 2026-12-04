from app.directors.schemas import Director

directors = [
    Director(director_id=1, name="Christopher Nolan"),
    Director(director_id=2, name="Martin Scorsese"),
    Director(director_id=3, name="Steven Spielberg"),
    Director(director_id=4, name="Quentin Tarantino"),
    Director(director_id=5, name="James Cameron"),
    Director(director_id=6, name="Peter Jackson"),
    Director(director_id=7, name="Ridley Scott"),
    Director(director_id=8, name="Denis Villeneuve"),
    Director(director_id=9, name="Tim Burton"),
    Director(director_id=10, name="Greta Gerwig"),
    Director(director_id=11, name="Wes Anderson"),
    Director(director_id=12, name="David Fincher"),
    Director(director_id=13, name="Francis Ford Coppola"),
    Director(director_id=14, name="Alfred Hitchcock"),
    Director(director_id=15, name="Stanley Kubrick"),
]

def find_director_by_id(director_id):
    for director in directors:
        if director.director_id == director_id:
            return director

    return None