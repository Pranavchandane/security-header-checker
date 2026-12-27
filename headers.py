import requests

security_headers = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "Strict-Transport-Security",
    "X-Content-Type-Options"
]

try:
    url = input("Enter the url: ")
    if not url.startswith(("http://","https://")):
        url = "https://" + url

    response = requests.get(url, timeout = 3)
    for header in security_headers:
        if header in response.headers:
            print(f"OK | {header}")
        else:
            print(f"Missing | {header}")
    print(response.status_code)

except requests.RequestException as e:
    print(f"Request failed: {e}")
    