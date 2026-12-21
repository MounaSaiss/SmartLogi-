import os
import uuid

from fastapi import UploadFile, HTTPException


UPLOAD_DIR = "uploads/preuves_livraison"

TAILLE_MAX = 5 * 1024 * 1024


class FileService:

    @staticmethod
    async def save_file(file: UploadFile):

        extension = os.path.splitext(file.filename or "")[1].lower()

        signatures = {
            ".jpg": b"\xff\xd8\xff",
            ".jpeg": b"\xff\xd8\xff",
            ".png": b"\x89PNG\r\n\x1a\n",
            ".pdf": b"%PDF-"
        }

        if extension not in signatures:
            raise HTTPException(
                status_code=400,
                detail="Format non autorisé"
            )

        contenu = await file.read(TAILLE_MAX + 1)

        if not contenu:
            raise HTTPException(
                status_code=400,
                detail="Fichier vide"
            )

        if len(contenu) > TAILLE_MAX:
            raise HTTPException(
                status_code=400,
                detail="Le fichier dépasse 5 Mo"
            )

        if not contenu.startswith(signatures[extension]):
            raise HTTPException(
                status_code=400,
                detail="Le contenu du fichier ne correspond pas à son extension"
            )

        nom_fichier = f"{uuid.uuid4()}{extension}"
        chemin = os.path.join(UPLOAD_DIR, nom_fichier)

        with open(chemin, "wb") as f:
            f.write(contenu)

        return chemin