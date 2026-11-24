from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str

    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Telefone: {self.telefone}')
        print(f'Email: {self.email}')
        print('=' *30)

lista_clientes = []

print('SOLICITANDO DADOS DE UM CLIENTE. ')
for i in range(3):
    dados = Cliente(
        nome = input('Informe seu nome: '),
        telefone = input('Informe seu telefone: '),
        email = input('Informe seu E-mail: '),
    )
    lista_clientes.append(dados)

print('\nEXIBINDO DADOS. ')
for cliente in lista_clientes:
    cliente.mostrar_dados()