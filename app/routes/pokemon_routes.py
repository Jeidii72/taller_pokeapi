from fastapi import APIRouter, HTTPException
from app.controllers.pokemon_controller import get_pokemon_info

router = APIRouter()

@router.get("/pokemon/{name}")
async def get_pokemon(name: str):
    result = await get_pokemon_info(name)
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
    return result