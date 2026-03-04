from fastapi import APIRouter
from pythonapi.service.jiuyan import crawl_jiuyan

router = APIRouter(
    prefix="/jiuyan",
    tags=["jiuyan"]
)

@router.get("/")
def read_jiuyan_root():
    result = crawl_jiuyan()
    return(result)