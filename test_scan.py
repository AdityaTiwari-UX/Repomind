from scan import scan

names = [name for _, _, _, _, name in scan("demo_app")]
assert names == ["TokenError", "TokenExpiredError", "check_token", "handle_request"], names
print("ok")