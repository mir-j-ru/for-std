from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Form
from sqldef import login, add_std
import hashlib
import uuid

app = FastAPI()

# Подключаем статику и шаблоны
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"result":"default"})

@app.get("/log", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="log.html", context={"res": ""})

@app.post("/logindef", response_class=HTMLResponse)
async def read_root(request: Request, name: str = Form(...), password: str = Form(...)):
    password = hashlib.sha256(password.encode())  # Не забываем про кодировку
    hex_dig = password.hexdigest()
    res = login(name, hex_dig)
    if res != False:
        response = templates.TemplateResponse(request=request, name="index.html", context={"result": "success"})
        response.set_cookie(key="test_for_std", value=res, max_age=60 * 60 * 24 * 365 * 10, httponly=True)
        return response
    else:
        return templates.TemplateResponse(request=request, name="log.html", context={"res": "неверный пороль или имя"})

@app.get("/regis", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="reg.html", context={"res": ""})

@app.post("/registerdef", response_class=HTMLResponse)
async def read_root(request: Request, name: str = Form(...), password: str = Form(...), amount: str = Form(...)):
    password = hashlib.sha256(password.encode())  # Не забываем про кодировку
    hex_dig = password.hexdigest()
    res = add_std(name, hex_dig, amount)
    if res != False:
        response = templates.TemplateResponse(request=request, name="index.html", context={"result":"success"})
        response.set_cookie(key="test_for_std", value=res, max_age=60 * 60 * 24 * 365 * 10, httponly=True)
        return response
    else:
        return templates.TemplateResponse(request=request, name="reg.html", context={"res": "такой пользователь уже есть"})
