# Custom exceptions
# app/exceptions/custom_exceptions.py

class UserNotFoundException(Exception):
    pass


class DuplicateUserException(Exception):
    pass


class JobNotFoundException(Exception):
    pass


class UnauthorizedActionException(Exception):
    pass


class DuplicateApplicationException(Exception):
    pass