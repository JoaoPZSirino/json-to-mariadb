import json

nome_arquivo = "resposta.json"

try:
    with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
        usuarios = json.load(arquivo)
    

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
        print(
            f"\n📋 Usuário {i}: {usuario['name']}\n"
            f"   Email {i}: {usuario['email']}\n"
            f"   Cidade {i}: {usuario['endereco']['cidade']}"
        )
        
except FileNotFoundError:
    print(f"Erro: Arquivo '{nome_arquivo}' não encontrado!")
except json.JSONDecodeError:
    print("Erro: Arquivo JSON inválido!")
except Exception as e:
    print(f"Erro inesperado: {e}")