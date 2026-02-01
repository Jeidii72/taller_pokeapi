## 📜 Descripción 📜
👨‍💻 API desarrollada con FastAPI que consume datos de la PokéAPI pública. El sistema procesa información técnica de Pokémon para devolver una respuesta estructurada y limpia , ideal para aplicaciones que requieren ID, nombre normalizado e imagen oficial. Proyecto basado en la arquitectura de capas (Rutas, Controladores y Servicios) vista en clase
Esta aplicación es un middleware desarrollado en FastAPI que consume datos de la PokeAPI. Su objetivo es proporcionar información técnica simplificada (ID, nombre, tipos ) de cualquier Pokémon de forma estructurada para facilitar su uso en aplicaciones clientes 👨‍💻

## 💻 Instalación 💻
Ubicarse en la carpeta que contendrá el proyecto localmente.

Abrir la terminal de comandos y ejecutar:
    git clone https://github.com/Jeidii72/taller_pokeapi.git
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
    Código 404: Ppkemon no encontrado.
    Respuesta: {"detail": "No encontrado"}.
    Explicación: Ocurre cuando el nombre ingresado no existe en los registros de la PokéAPI