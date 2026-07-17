from database import create_data_base 
from fastapi import FastAPI
from models import *
from exception import * 
from routers import WareRouter, PackRouter, WayRouter

app = FastAPI()

create_data_base()
handler_validate_exception(app)
handler_global_exception(app)
handler_http_exception(app)

app.include_router(WareRouter)
app.include_router(PackRouter)
app.include_router(WayRouter)

@app.get("/")
def home():
    return {
        "message": "Đã trỏ API thành công"
    }

 