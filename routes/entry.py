from fastapi import APIRouter


entry_root = APIRouter()

# endpoint 
@entry_root.get("/")
def apiRunning():
    return {
        "status": "ok",
        "message": "API is running",
    }