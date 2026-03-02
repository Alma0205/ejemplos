from fastapi import APIRouter
from app.models.age_model import AgeRequest
from app.services.age_service import AgeService

router = APIRouter()

@router.post("/calculate-age", summary="Calcula la edad desde años de nacimiento")
def calculate_age(request: AgeRequest):
    """Endpoint (Organism) que delega la lógica al servicio."""
    return AgeService.get_processed_ages(request.birth_years)
