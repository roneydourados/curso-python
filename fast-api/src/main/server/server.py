import uvicorn
from fastapi import FastAPI

from src.main.routes.users_routes import users_routes

app = FastAPI()
app.include_router(users_routes)

if __name__ == "__main__":
    uvicorn.run("src.main.server.server:app", host="0.0.0.0", port=8000, reload=True)