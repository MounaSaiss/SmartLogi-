
from app.core.exceptions import (
    ResourceNotFoundException,
    ResourceConflictException,
    BusinessRuleException
)


class UtilisateurNotFoundException(ResourceNotFoundException):
    pass


class UtilisateurEmailAlreadyUsedException(ResourceConflictException):
    pass


class UtilisateurInvalidRoleException(BusinessRuleException):
    pass


class UtilisateurInvalidLinkException(BusinessRuleException):
    pass
