from fastapi import FastAPI
from pythonapi.api.eastmoney.routers import router as eastmoney_router
from pythonapi.api.jiuyan.routers import router as jiuyan_router
from pythonapi.api.baidu.routers import router as baidu_router


app = FastAPI()

app.include_router(jiuyan_router)
app.include_router(eastmoney_router)
app.include_router(baidu_router)
@app.get("/")
def read_root():
    return {"Hello": "World"}
