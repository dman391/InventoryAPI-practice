from fastapi import APIRouter

category_router = APIRouter(prefix = "/categories", tags = ["category"])

@category_router.get("/test")
def test():
    return {"message" : "blala"}