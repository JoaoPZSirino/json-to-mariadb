import json
from db import get_connection

conn = get_connection()
cursor = conn.cursor()  # cria o cursor aqui, depois de ter a conexão

# Agora você pode usar cursor.execute() normalmente

nome_arquivo = "resposta.json"

try:
    with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
        usuarios = json.load(arquivo)
except FileNotFoundError:
    print(f"Erro: Arquivo '{nome_arquivo}' não encontrado!")
except json.JSONDecodeError:
    print("Erro: Arquivo JSON inválido!")
except Exception as e:
    print(f"Erro inesperado: {e}")
    

todos_usuarios = []

for usuario in usuarios:
    dados_usuario = {
        'id': usuario['id'],
        'name': usuario['name'],
        'username': usuario['username'],
        'email': usuario['email'],
        'telefone': usuario['phone'],
        'website': usuario['website'],
        'endereco': {
            'rua': usuario['address']['street'],
            'suite': usuario['address']['suite'],
            'cidade': usuario['address']['city'],
            'cep': usuario['address']['zipcode'],
            'latitude': usuario['address']['geo']['lat'],
            'longitude': usuario['address']['geo']['lng']
        },
        'empresa': {
            'nome': usuario['company']['name'],
            'slogan': usuario['company']['catchPhrase'],
            'negocio': usuario['company']['bs']
        }
    }
    todos_usuarios.append(dados_usuario)

print(f"✅ {len(todos_usuarios)} usuários processados!")

for i, usuario in enumerate(todos_usuarios, start=1):
        # Inserir empresa
    cursor.execute(
        "INSERT INTO empresas (nome, slogan, negocio) VALUES (?, ?, ?)",
        (usuario['empresa']['nome'],
         usuario['empresa']['slogan'],
         usuario['empresa']['negocio'])
    )
    empresa_id = cursor.lastrowid

    # Inserir endereço
    cursor.execute(
        "INSERT INTO enderecos (rua, suite, cidade, cep, latitude, longitude) VALUES (?, ?, ?, ?, ?, ?)",
        (usuario['endereco']['rua'],
         usuario['endereco']['suite'],
         usuario['endereco']['cidade'],
         usuario['endereco']['cep'],
         usuario['endereco']['latitude'],
         usuario['endereco']['longitude'])
    )
    endereco_id = cursor.lastrowid

    # Inserir usuário
    cursor.execute(
        "INSERT INTO usuarios (id, name, username, email, telefone, website, endereco_id, empresa_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (usuario['id'],
         usuario['name'],
         usuario['username'],
         usuario['email'],
         usuario['telefone'],
         usuario['website'],
         endereco_id,
         empresa_id)
    )

    print(f"✅ Usuário {i} inserido: {usuario['name']}")

# Salva todas as alterações
conn.commit()
cursor.close()
conn.close()
print("Todos os usuários foram inseridos com sucesso!")
    
