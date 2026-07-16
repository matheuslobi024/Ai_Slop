from fastapi import APIRouter

router = APIRouter(prefix="/ebooks", tags=["ebooks"])

@router.get("")
def list_ebooks():
    return {"message": "List ebooks route"}
