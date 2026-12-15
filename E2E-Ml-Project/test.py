import requests

r = requests.get("https://api.ipstack.com/?access_key=eeeb9a623a006997ce7ad5ccf2c602c0")
print(r.status_code)
print(r.text)