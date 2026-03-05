from fastapi import APIRouter

router = APIRouter()

@router.get("/jewelry")
def get_jewelry():
    return {
        "items": [
            {
                "name": "Diamond Ring",
                "price": 50000
            },
            {
                "name": "Gold Necklace",
                "price": 30000
            }
        ]
    }