import requests

url = "https://0a2700ab03940617809012ce006600b4.web-security-academy.net/"
try:
    r = requests.get(url, timeout=15)
    print("STATUS:", r.status_code)
    print("LENGTH:", len(r.text))
    print("SAMPLE:", r.text[:200].replace('\n',' '))
except Exception as e:
    print("ERROR:", repr(e))
