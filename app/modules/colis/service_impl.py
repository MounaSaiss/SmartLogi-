
from app.modules.colis.service import ColisService
from app.modules.colis.repository import ColisRepository
from app.modules.colis.mapper import ColisMapper
from app.modules.colis.schemas import StatutColis
from app.core.exceptions import (
    ResourceNotFoundException,
    BusinessRuleException
)
from app.modules.historique_statuts.models import HistoriqueStatut
from datetime import datetime
from app.modules.livreurs.repository import LivreurRepository
from fastapi import UploadFile
from app.modules.colis.file_service import FileService
import os

class ColisServiceImpl(ColisService):

    def __init__(
        self,
        repository: ColisRepository,
        historique_repository,
        livreur_repository: LivreurRepository
    ):
        self.repository = repository
        self.historique_repository = historique_repository
        self.livreur_repository = livreur_repository
        
        
    def get_all_colis(self):
        colis = self.repository.get_all()
        return [ColisMapper.to_response(c) for c in colis]

    def get_colis_by_id(self, colis_id):
        colis = self.repository.get_by_id(colis_id)

        if not colis:
            raise ResourceNotFoundException("Colis introuvable", 404)

        return ColisMapper.to_response(colis)


    def generate_reference(self):
        dernier_colis = self.repository.get_last_colis()

        if dernier_colis:
            numero = dernier_colis.id + 1
        else:
            numero = 1

        annee = datetime.now().year
        return f"SL-{annee}-{numero:06d}"


    def create_colis(self, data):
        colis = ColisMapper.to_entity(data)
        colis.reference = self.generate_reference()
        created_colis = self.repository.create(colis)
        return ColisMapper.to_response(created_colis)

#LMethode pour affecter un livreur à un colis
    def assigner_livreur(self, colis_id: int, livreur_id: int):

        colis = self.repository.get_by_id(colis_id)

        if not colis:
            raise ResourceNotFoundException("Colis introuvable", 404)

        livreur = self.livreur_repository.get_by_id(livreur_id)

        if not livreur:
            raise ResourceNotFoundException("Livreur introuvable", 404)

        statuts_autorises = [
            StatutColis.CREE,
            StatutColis.COLLECTE,
            StatutColis.EN_STOCK
        ]

        if StatutColis(colis.statut) not in statuts_autorises:
            raise BusinessRuleException("Ce colis ne peut plus être affecté")

        if colis.zone_id != livreur.zone_id:
            raise BusinessRuleException(
                "Le livreur doit appartenir à la même zone que le colis"
            )

        ancien_livreur_id = colis.livreur_id

        self.repository.assigner_livreur(colis, livreur_id)

        historique = HistoriqueStatut(
            colis_id=colis.id,
            ancien_statut=colis.statut,
            nouveau_statut=colis.statut,
            commentaire=f"Livreur {livreur_id} affecté au colis"
        )

        self.historique_repository.add(historique)

        self.repository.db.commit()
        self.repository.db.refresh(colis)

        return ColisMapper.to_response(colis)


    def update_statut(self, colis_id: int, nouveau_statut: StatutColis):

        colis = self.repository.get_by_id(colis_id)

        if not colis:
            raise ResourceNotFoundException("Colis introuvable", 404)

        transitions = {
            StatutColis.CREE: StatutColis.COLLECTE,
            StatutColis.COLLECTE: StatutColis.EN_STOCK,
            StatutColis.EN_STOCK: StatutColis.EN_TRANSIT,
            StatutColis.EN_TRANSIT: StatutColis.LIVRE
        }

        statut_actuel = StatutColis(colis.statut)

        if transitions.get(statut_actuel) != nouveau_statut:
            raise BusinessRuleException("Transition de statut non autorisée")
        
        if (
            nouveau_statut == StatutColis.LIVRE
            and not colis.chemin_preuve_livraison
        ):
            raise BusinessRuleException(
                "Une preuve de livraison est obligatoire pour livrer le colis"
            )

        ancien_statut = colis.statut
        updated_colis = self.repository.update(colis, nouveau_statut.value)
        
        historique = HistoriqueStatut(
            colis_id=colis.id,
            ancien_statut=ancien_statut,
            nouveau_statut=nouveau_statut.value
        )

        self.historique_repository.add(historique)
        self.repository.db.commit()
        self.repository.db.refresh(updated_colis)
        return ColisMapper.to_response(updated_colis)
    

    async def ajouter_preuve_livraison(self, colis_id: int, file: UploadFile):
        colis = self.repository.get_by_id(colis_id)
        historique = HistoriqueStatut(
            colis_id=colis.id,
            ancien_statut=colis.statut,
            nouveau_statut=colis.statut,
            commentaire="Preuve de livraison ajoutée"
        )

        self.historique_repository.add(historique)
        if not colis:
            raise ResourceNotFoundException("Colis introuvable", 404)

        if colis.statut != StatutColis.EN_TRANSIT.value:
            raise BusinessRuleException(
                "La preuve peut être ajoutée uniquement lorsque le colis est EN_TRANSIT"
            )

        chemin = await FileService.save_file(file)
        
        try:
            colis.chemin_preuve_livraison = chemin

            self.repository.db.commit()
            self.repository.db.refresh(colis)

        except Exception:
            self.repository.db.rollback()

            if os.path.exists(chemin):
                os.remove(chemin)

            raise

        return ColisMapper.to_response(colis)