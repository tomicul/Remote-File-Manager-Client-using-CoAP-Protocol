from enum import IntEnum


class MessageTypes(IntEnum):
    CON = 0
    NON = 1
    ACK = 2
    RST = 3

class MethodCodes(IntEnum):
    # request codes
    GET = 1
    POST = 2
    PUT = 3
    DELETE = 4
    MOVE = 5
    UPLOAD = 6

class ResponseCodes(IntEnum):
    # success codes - 2.xx
    CREATED = 65
    DELETED = 66
    VALID = 67
    CHANGED = 68
    CONTENT = 69

    # client error codes - 4.xx
    BAD_REQUEST = 128
    UNAUTHORIZED = 129
    BAD_OPTION = 130
    FORBIDDEN = 131
    NOT_FOUND = 132
    METHOD_NOT_ALLOWED = 133

    # server error codes - 5.xx
    INTERNAL_SERVER_ERROR = 134
    NOT_IMPLEMENTED = 135