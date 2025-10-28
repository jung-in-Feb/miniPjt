from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import dbtest

app = FastAPI()
templates = Jinja2Templates(directory="templates")
 
@app.get("/", response_class=HTMLResponse)
async def form_get(request: Request):
    members = dbtest.selectUserAll()
    #print( members )
    return templates.TemplateResponse("result.html", {"request": request,   "members":members})

 