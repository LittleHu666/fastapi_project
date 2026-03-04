from fastapi import APIRouter
from pythonapi.service.text_baidu import crawl_baidu

router = APIRouter(
    prefix="/baidu",
    tags=["baidu"]
)

@router.get("/")
def read_jiuyan_root():
    result = crawl_baidu()
    return(result)