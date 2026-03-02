from app.utils.pandas_processor import calculate_ages_vectorized
from datetime import datetime

class AgeService:
    """Molecules: Coordina la lógica de negocio"""
    
    @staticmethod
    def get_processed_ages(years: list):
        current_year = datetime.now().year
        results = calculate_ages_vectorized(years)
        return {
            "current_year": current_year,
            "results": results
        }
