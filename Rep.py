import requests

#token
Token = "Digite seu token do GitHub aqui"  # Substitua pelo seu token do GitHub

headers = {
    'Authorization': f'token {Token}',
    'Accept': 'application/vnd.github.v3+json',}

url = input("Digite o Link do GitHub para obter seus repositórios: ")

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    if isinstance(data, list):
        for repo in data:
            print(f"Repositório: {repo['name']}")
    else:
        print("Dados não são uma lista de repositórios.")
else:
    print(f"Erro ao acessar a API do GitHub: {response.status_code}")