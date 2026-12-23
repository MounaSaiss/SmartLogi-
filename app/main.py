from fastapi import FastAPI
from app.core.exceptions import sdms_exception_handler, SDMSException

from app.modules.zones.router import router  as zones_router
from app.modules.livreurs.router import router as livreurs_router
from app.modules.clients_expediteurs.router import router as clients_expediteurs_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.colis.router import router as colis_router
from app.modules.historique_statuts.router import router as historique_statuts_router
from app.modules.users.auth_router import router as auth_router
from app.modules.users.router import router as users_router

app = FastAPI(title="SmartLogi") #création de l'application 

#gestion des exceptions personnalisées
app.add_exception_handler(SDMSException, sdms_exception_handler)

@app.get("/")
def home():
    return {"message": "SmartLogi API  running"}


# Routers
app.include_router(zones_router) 
app.include_router(livreurs_router)
app.include_router(clients_expediteurs_router)
app.include_router(destinataires_router)
app.include_router(colis_router)
app.include_router(historique_statuts_router)
app.include_router(auth_router)
app.include_router(users_router)