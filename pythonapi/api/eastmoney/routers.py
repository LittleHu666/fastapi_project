from fastapi import APIRouter
from pythonapi.service.eastmoney import crawl_eastmoney

router = APIRouter(
    prefix="/eastmoney",
    tags=["eastmoney"]
)

@router.get("/")
def read_eastmoney_root():
    result = crawl_eastmoney()
    return(result)