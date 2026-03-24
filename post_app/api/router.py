from fastapi import APIRouter, status
from fastapi.responses import JSONResponse


from api.auth import router as auth_router
from api.posts import router as posts_router


common_router = APIRouter()

common_router.include_router(auth_router)
common_router.include_router(posts_router)

@common_router.get("/")
def root():
  
    return JSONResponse({"Hello": "World"}, status_code = status.HTTP_200_OK)


