from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Clientes:
    nome: str
    email: str
    telefone: int
    endereco: str

lista_clientes = []

arquivo = 'fornecedor.csv'
with open(arquivo, 'r') as fornecedor:
    for linha in fornecedor:
        nome, email, telefone, endereco = linha.strip().split(',')
        lista_clientes.append(Clientes(
            nome=nome , email=str(email), telefone=telefone, endereco=str(endereco)
            ))

print('\nExibindo dados dos clientes: ')
for cliente in lista_clientes:
    print(f'Nome: {cliente.nome}')
    print(f'E-mail: {cliente.email}')
    print(f'Telefone: {cliente.telefone}')
    print(f'Endereço: {cliente.endereco}')
    print('-' *40)