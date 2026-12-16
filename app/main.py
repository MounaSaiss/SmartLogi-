from fastapi import FastAPI

from app.modules.zones.router import router  as zones_router
app = FastAPI(title="SmartLogi") #création de l'application 

# Routers
app.include_router(zones_router)   


@app.get("/")
def home():
    return {"message": "SmartLogi API  running"}