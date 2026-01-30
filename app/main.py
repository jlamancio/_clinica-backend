from fastapi import FastAPI

# Instanciando a aplicação
app = FastAPI(title="Clínica Médica - API ZETA")

@app.get("/")
def read_root():
    """Endpoint inicial para validar se o servidor está ativo."""
    return {"status": "Online", "projeto": "Full-Stack Clínica Médica"}

def read_root():
    return {
        "status": "Online",
        "modulo": "Backend FastAPI",
        "v": "LTS" 
    }