from dataclasses import dataclass
import os
os.system('cls')

# CRIE UMA CLASSE PARA OS DADOS DE UM CLIENTE.
# DADOS: NOME, TELEFONE E E-MAIL.

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str

lista_clientes = []

print('SOLICITANDO DADOS DO CLIENTE. ')
for i in range(1):
    dados = Cliente(
        nome = input('Informe seu nome: '),
        telefone = int(input('Informe seu numero de telefone: ')),
        email = input('Informe seu E-mail: '),
    )
    lista_clientes.append(dados)

print('\nEXIBINDO DADOS')
for cliente in lista_clientes:
    print(f'Nome: {cliente.nome}')
    print(f'Telefone: {cliente.telefone}')
    print(f'E-mail: {cliente.email}')
    print('=' *15)
