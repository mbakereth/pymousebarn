from enum import Enum

class MousebarnFetchErrorCode(Enum):
    ACCESS_DENIED = 0,
    """ Invalid or expired API key"""

    PARAMETER_ERROR = 1,
    """ Error in input parameters """

    SERVER_ERROR = 2,
    """ Error returned by the API server """

    FORMAT_ERROR = 3,
    """ Unexpected response format """
    
class MousebarnFetchError(Exception):
    """Exception raised when a REST API call fails """

    def __init__(self, code: MousebarnFetchErrorCode, message : str):
        self.message = message
        self.code = code
        super().__init__(self.message)

