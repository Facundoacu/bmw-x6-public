# Requisitos del proyecto
- Python 3.10+
- LangChain
- requests
- langchain-google-genai
# Instalación
- FastAPI
- Uvicorn
```powershell
python -m venv venv
.\venv\Scripts\activate
pip install langchain requests langchain-google-genai
pip install "fastapi[all]"
pip install fastapi uvicorn 
```
# Ejecutar proyecto

```
    Ejecutar python -m agente.main
    Ejecutar FastAPI uvicorn agente.main_fastapi:app --reload

```

