
class SDMSException(Exception):
    """Exception de base du projet SmartLogi."""

    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class ResourceNotFoundException(SDMSException):
    """Ressource introuvable."""

    def __init__(self, message: str = "Ressource introuvable"):
        super().__init__(message, 404)


class ResourceConflictException(SDMSException):
    """Conflit avec une règle ou une ressource existante."""

    def __init__(self, message: str = "Conflit"):
        super().__init__(message, 409)


class AccessDeniedException(SDMSException):
    """Action interdite."""

    def __init__(self, message: str = "Accès refusé"):
        super().__init__(message, 403)


class BusinessRuleException(SDMSException):
    """Règle métier non respectée."""

    def __init__(self, message: str = "Règle métier non respectée"):
        super().__init__(message, 422)
