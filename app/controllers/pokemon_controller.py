from app.services.poke_service import PokeService

async def get_pokemon_info(name: str):
    data = await PokeService.get_pokemon_data(name)
    if not data:
        return {"error": "No encontrado", "status": 404}
    
    return {
        "id": data["id"],
        "nombre": data["name"].upper(),
        "imagen": data["sprites"]["front_default"]
    }