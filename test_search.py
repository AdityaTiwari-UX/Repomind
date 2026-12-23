from search import search

report = "Expired access tokens cause a 500 response instead of an authentication error."
names = [result[4] for result in search("demo_app", report)]
assert {"handle_request", "check_token", "TokenExpiredError"} <= set(names[:3]), names
print("ok")