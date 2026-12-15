class SDMSException(Exception):
    def __init__(self, message, status_code=400):
        self.message = message
        self.status_code = status_code


class ResourceNotFoundException(SDMSException):
    pass


class ResourceConflictException(SDMSException):
    pass


class AccessDeniedException(SDMSException):
    pass


class BusinessRuleException(SDMSException):
    pass