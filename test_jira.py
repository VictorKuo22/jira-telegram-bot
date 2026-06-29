import requests
from requests.auth import HTTPBasicAuth

EMAIL = "victor.kuo@innotech.me"
API_TOKEN = "ATATT3xFfGF0aZfFEP0Mkkdd4IGJgDjZUNadPJHlLkeERDHV2ddDr2gZio2_tmCMsu6bbOrykqI7buB7sWia-1Zvz8HX8XJD9_YfNmFjCZYAIzwaEFD_MC4UtKJUMGw2VgzU5Iek-o9d7ZoMZRkYTu4QCcQIMYvjtKydZY9a1czvdfcWVoWhAOE=08285793"
DOMAIN = "innotech"  # 例如 abccompany

url = f"https://{DOMAIN}.atlassian.net/rest/api/3/myself"

response = requests.get(
    url,
    auth=HTTPBasicAuth(EMAIL, API_TOKEN),
    headers={
        "Accept": "application/json"
    }
)

print("Status Code:", response.status_code)
print(response.text)