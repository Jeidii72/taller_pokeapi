import httpx

class PokeService:
    BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

    @staticmethod
    async def get_pokemon_data(name: str):
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{PokeService.BASE_URL}{name.lower()}")
            if response.status_code == 404:
                return None # Manejo básico de error [cite: 38]
            return response.json()