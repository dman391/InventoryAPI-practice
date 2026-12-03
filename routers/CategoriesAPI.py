from fastapi import APIRouter

category_router = APIRouter(prefix = "/categories", tags = ["category"])


@category_router.get("/thisworks")
def test():
    return {"message" : "this works"}