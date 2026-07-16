from fastapi import APIRouter

router = APIRouter(tags=["landing"])

@router.get("/")
def landing_page():
    return {"message": "Landing page"}
