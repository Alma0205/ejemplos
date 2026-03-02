from fastapi import APIRouter

router = APIRouter()

@router.get("/greet", summary="Saluda al usuario")
def greet(name: str = "Invitado"):
    """Saludo simple (Organism)"""
    return {"message": f"¡Hola, {name}! Bienvenido a la API limpia."}
