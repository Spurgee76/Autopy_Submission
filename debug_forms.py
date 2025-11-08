import requests
from bs4 import BeautifulSoup
url = "https://0a4f002504f41ec0809808b200f100d9.web-security-academy.net/login"
print("Fetching:", url)
r = requests.get(url, timeout=12)
print("STATUS:", r.status_code, "LENGTH:", len(r.content))
soup = BeautifulSoup(r.text, "html.parser")
forms = soup.find_all("form")
print("Found forms:", len(forms))
for i, form in enumerate(forms, 1):
    action = form.get("action")
    method = form.get("method")
    print(f"--- FORM {i} ---")
    print("action:", action, "method:", method)
    inputs = form.find_all("input")
    for inp in inputs:
        name = inp.get("name")
        itype = (inp.get("type") or "text")
        val  = inp.get("value") or ""
        req  = "required" if inp.has_attr("required") else ""
        print("  input:", "name="+str(name), "type="+str(itype), "value="+str(val), req)
