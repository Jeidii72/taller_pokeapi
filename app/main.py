from fastapi import FastAPI
from app.routes.pokemon_routes import router # Aquí estaba el error de tu imagen

app = FastAPI(title="Taller PokeAPI")
app.include_router(router)