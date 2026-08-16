class CodeChefError(Exception):
    pass


class CodeChefUserNotFound(CodeChefError):
    pass


class CodeChefProfileUnavailable(CodeChefError):
    pass


class CodeChefRateLimited(CodeChefError):
    pass


class CodeChefUnavailable(CodeChefError):
    pass