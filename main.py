import requests
from getpass import getpass

url = "http://127.0.0.1:9999/v1/models"

secret = getpass("Enter your key: ")

headers = {
    "Authorization": f"Bearer {secret}"
}

response = requests.get(url,headers=headers)

data = response.json()

print(response.status_code)
print(data)



