# Requisitos del proyecto
- Python 3.10+
- LangChain
- requests
- langchain-google-genai
- Docker
# Instalación
- FastAPI
- Uvicorn
- https://www.docker.com/products/docker-desktop/
```powershell
python -m venv venv
.\venv\Scripts\activate
pip install langchain requests langchain-google-genai
pip install "fastapi[all]"
pip install fastapi uvicorn 
pip install pymongo
```
# Ejecutar proyecto

```
    Ejecutar python -m agente.main
    Ejecutar FastAPI uvicorn agente.main_fastapi:app --reload
    Ejecutar docker = docker start mongo_guarani si esta creado
    Ejecutar docker = docker run -d --name mongo_guarani -p 27017:27017 mongo si no esta creado
```

