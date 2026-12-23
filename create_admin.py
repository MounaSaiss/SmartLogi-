from getpass import getpass

from app.core.database import SessionLocal
from app.modules.users.repository import UtilisateurRepository
from app.modules.users.schemas import UtilisateurCreate
from app.modules.users.service_impl import UtilisateurServiceImpl
from app.modules.users.models import RoleUtilisateur


db = SessionLocal()

email = input("Email du gestionnaire : ")
mot_de_passe = getpass("Mot de passe : ")

data = UtilisateurCreate(
    email=email,
    mot_de_passe=mot_de_passe,
    role=RoleUtilisateur.GESTIONNAIRE
)

repository = UtilisateurRepository(db)
service = UtilisateurServiceImpl(repository)

utilisateur = service.create_utilisateur(data)

print(f"Gestionnaire créé avec succès , ID : {utilisateur.id}")

db.close()