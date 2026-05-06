# Autor: Davy Santos

import requests

cnpj = input('Digite o CNPJ: ')
url = f"https://api.opencnpj.org/{cnpj}"
resposta = requests.get(url)

dados = resposta.json()

print(f"cnpj: {dados['cnpj']}")
print(f"razão social: {dados['razao_social']}")
print(f"nome fantasia: {dados['nome_fantasia']}")
print(f"atividade principal: {dados['atividade_principal']}")



