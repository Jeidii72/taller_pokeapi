# [Professional Card](https://elliotgaramendi.github.io/professional-card/)

[![Professional Card](https://i.postimg.cc/Kj0n9C4f/elliotgaramendi-card.png)](https://elliotgaramendi.github.io/professional-card/)

## 📜 Descripción 📜
👨‍💻 API desarrollada con FastAPI que consume datos de la PokéAPI pública. El sistema procesa información técnica de Pokémon para devolver una respuesta estructurada y limpia , ideal para aplicaciones que requieren ID, nombre normalizado e imagen oficial. Proyecto basado en la arquitectura de capas (Rutas, Controladores y Servicios) vista en clase
Entrega el identificador único, el nombre oficial (normalizado a mayúsculas) y el enlace directo a la imagen frontal.
Está diseñada para alimentar aplicaciones de catálogo, enciclopedias digitales (Pokédex) o sistemas de tarjetas coleccionables que requieran datos ligeros y procesados 👨‍💻

## 💻 Instalación 💻
Ubicarse en la carpeta que contendrá el proyecto localmente.

Abrir la terminal de comandos y ejecutar:
    git clone https://github.com/tu-usuario/taller_pokeapi.git
    cd taller_pokeapi
    pip install fastapi uvicorn httpx
    uvicorn app.main:app --reload
Abrir el navegador en http://127.0.0.1:8000/docs para ver el contrato interactivo.

## 📚 Tecnologías principales 📚
Tecnología,Versión,Descripción
Python,3.13,Lenguaje de programación base.
FastAPI,0.128.0,Framework para la creación de la API.
HTTPX,Actual,Cliente para consumo de APIs externas.
Uvicorn,Actual,Servidor ASGI para ejecutar la aplicación.

## 🛠️ Contrato de la API 🛠️

🔹 Endpoints utilizados 
    URL: /pokemon/{name} 
    Método: GET 
    Parámetro: name (Nombre del Pokémon) 
    Ejemplo: http://127.0.0.1:8000/pokemon/Bulbasaur

## ✅ Respuesta Exitosa (JSON)
{
  "id": 1,
  "nombre": "BULBASAUR",
  "imagen": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/1.png"
}

## ❌ Manejo de Errores 
    Código 404: Ocurre si el Pokémon no existe en la API externa.
    Respuesta: {"detail": "No encontrado"}.
    Explicación: Se valida la respuesta del servicio; si es nula, el controlador lanza la excepción