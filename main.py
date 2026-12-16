from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Form
from sqldef import login, add_std
import hashlib

app = FastAPI()

# Подключаем статику и шаблоны
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/log", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="log.html", context={"res": ""})

@app.post("/logindef", response_class=HTMLResponse)
async def read_root(request: Request, name: str = Form(...), password: str = Form(...)):
    password = hashlib.sha256(password.encode())  # Не забываем про кодировку
    hex_dig = password.hexdigest()
    if login(name, hex_dig) == True:
        return templates.TemplateResponse(request=request, name=".html")
    else:
        return templates.TemplateResponse(request=request, name="log.html", context={"res": "неверный пороль или имя"})

@app.post("/registerdef", response_class=HTMLResponse)
async def read_root(request: Request, name: str = Form(...), password: str = Form(...), type: str = Form(...)):
    password = hashlib.sha256(password.encode())  # Не забываем про кодировку
    hex_dig = password.hexdigest()
    if add_std(name, hex_dig, type) == True:
        return templates.TemplateResponse(request=request, name="index.html")
    else:
        return templates.TemplateResponse(request=request, name="log.html", context={"res": "неверный пороль или имя"})