from fastapi import FastAPI
from api.routes.auth import auth_router
from api.routes.user import user_router
from middleware.logging import log_requests

app = FastAPI()

app.middleware("http")(log_requests)

@app.get("/")
def routes():
    return {"Welcome to Fastapi-Auth-Service"}
app.include_router(auth_router, prefix="/auth")
app.include_router(user_router, prefix="/user")
