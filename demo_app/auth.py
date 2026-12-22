class TokenError(Exception):
    pass


class TokenExpiredError(Exception):
    pass


def check_token(token):
    if token == "expired":
        raise TokenExpiredError
    if token != "valid":
        raise TokenError
    return "aditya"


def handle_request(token):
    try:
        return 200, check_token(token)
    except TokenError:
        return 401, "invalid token"
    except Exception:
        return 500, "server error"