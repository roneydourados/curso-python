from fastapi import FastAPI

from src.main.routes.ia_routes import ia_routes
from src.main.routes.users_routes import users_routes

app = FastAPI()

#Registrar as rotas da api
app.include_router(users_routes)
app.include_router(ia_routes)