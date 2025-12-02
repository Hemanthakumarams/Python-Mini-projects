import requests

r = requests.get("http://jsonplaceholder.typicode.com/posts/1")
print("Status :", r.status_code)
print("Header:", r.headers)
print("URL:", r.url)
print("Body :", r.text[:120], "...")