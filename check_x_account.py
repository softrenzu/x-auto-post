import os
import requests
from requests_oauthlib import OAuth1

auth = OAuth1(
    os.environ["X_API_KEY"],
    os.environ["X_API_SECRET"],
    os.environ["X_ACCESS_TOKEN"],
    os.environ["X_ACCESS_TOKEN_SECRET"],
    signature_type="AUTH_HEADER",
)

r = requests.get("https://api.x.com/2/users/me", auth=auth)
print(r.status_code)
print(r.text)
