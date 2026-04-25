from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, field_validator, ValidationError
from typing import Union

templates = Jinja2Templates(directory='templates')

#петант модель 
class CalculationInput(BaseModel):
    a: Union[int,float]
    b: Union[int,float]
    operation: str

    @field_validator('operation')
    @classmethod
    def validator_operation(cls,v):
        if v not in ['+','-','*','/']:
            raise ValueError('Неизвестная ошибка')
        return v

class CalculationOutput(BaseModel):
    c: Union[int,float] = 0
    a: Union[int,float] = 0
    b: Union[int,float] = 0 
    operation: str = None
    error:Union[str, None]= None

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.HTML", {"request": request})

def calculate(a: int, b: int, operation: str):
    if operation=="+":
        return a+b
    elif operation=="-":
        return a-b
    elif operation=='*':
        return a*b
    elif operation=="/":
        return a/b
    
@app.get("/calc", response_class=HTMLResponse)
async def calc(request: Request, a: str, operation: str, b: str):
    try:
        # Пытаемся создать модель входных данных
        calc_input = CalculationInput(a=a, b=b, operation=operation)
        c = calculate(calc_input.a, calc_input.b, calc_input.operation)
        
        # Создаем объект результата с МАЛЕНЬКОЙ буквы
        result_res = CalculationOutput(
            a=calc_input.a, 
            b=calc_input.b, 
            operation=calc_input.operation, 
            c=c
        )
        return templates.TemplateResponse(request, "calc.HTML", {"request": request, "res": result_res})

    except (ValueError, ValidationError):
        # Если ошибка, создаем объект результата с текстом ошибки
        # Берем исходные a и b, так как модель могла не создаться
        error_res = CalculationOutput(
            error='Брат, ты что-то перепутал в цифрах или знаках'
        )
        return templates.TemplateResponse(request, "calc.HTML", {"request": request, "res": error_res})

    except Exception as e:
        error_res = CalculationOutput(
            error='Брат, произошла неизвестная ошибка'
        )
        return templates.TemplateResponse(request, "calc.HTML", {"request": request, "res": error_res})

@app.post("/calc_post", response_class=HTMLResponse)
async def calc_post(request:Request, a: str = Form(...),b: str= Form(...)):
    c=int(a)+int(b)
    return templates.TemplateResponse(request, "calc.HTML", {"request": request, "c":c})


@app.get("/name", response_class=HTMLResponse)
async def name(request: Request, name:str):
    return templates.TemplateResponse(request, "name.HTML", {"request": request, "name":name})

@app.post("/age", response_class=HTMLResponse)
async def calc_post(request:Request, name: str = Form(...),age: str= Form(...)):
    return templates.TemplateResponse(request, "age.HTML", {"request": request, "name":name , "age":age})

@app.get("/verifi",response_class=HTMLResponse)
async def verifi(request: Request, name:str,email:str,age:str,password:str):
    flag_name=False
    flag_email=False
    flag_age=False
    flag_password=False
    email_list=("@mail.ru","@yandex.ru","@gmail.com")
    error_list=[]
    if  len(name)>0:
        flag_name=True
    else:
        error_list.append("Ошибка в имени")
    if email.endswith(email_list):
        flag_email = True
    else:
        error_list.append("Неверный домен почты")
    if age.isdigit():
        if int(age)>=18:
            flag_age=True
        else:
            error_list.append("Вы слишком молоды")
    else:
        error_list.append("Вы ввели буквы")
    if len(password)>=8:
        flag_password=True
    else:
        error_list.append("Пароль меньше 8 символов")
    if flag_age and flag_email and flag_name and flag_password:
        return templates.TemplateResponse(request, "verifi.HTML", {"request": request, "name":name,"age":age,"email":email,"password":password})
    else:
        return templates.TemplateResponse(request, "verifi.HTML", {"request": request,"error_list":error_list })

@app.post("/verifi_post",response_class=HTMLResponse)
async def verifi_post(request:Request, name: str = Form(""),age: str= Form(""),email: str=Form(""),password: str= Form("")):
    flag_name=False
    flag_email=False
    flag_age=False
    flag_password=False
    email_list=("@mail.ru","@yandex.ru","@gmail.com")
    error_list=[]
    if  len(name)>0:
        flag_name=True
    else:
        error_list.append("Ошибка в имени")
    if email.endswith(email_list):
        flag_email = True
    else:
        error_list.append("Неверный домен почты")
    if age.isdigit():
        if int(age)>=18:
            flag_age=True
        else:
            error_list.append("Вы слишком молоды")
    else:
        error_list.append("Вы ввели буквы")
    if len(password)>=8:
        flag_password=True
    else:
        error_list.append("Пароль меньше 8 символов")
    if flag_age and flag_email and flag_name and flag_password:
        return templates.TemplateResponse(request, "verifi.HTML", {"request": request, "name":name,"age":age,"email":email,"password":password})
    else:
        return templates.TemplateResponse(request, "verifi.HTML", {"request": request,"error_list":error_list })