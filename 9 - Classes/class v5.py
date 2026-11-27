from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str

    # Função dentro da classe.
    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Telefone: {self.telefone}')
        print(f'Email: {self.email}')
        print('=' *30)
    # Função somente para enviar e-mails..
    def email_marketing(self):
        print(f'Nome: {self.nome}')
        print(f'Email: {self.email}')
        print('=' *30)
    # Função somente para enviar mensagens..
    def whatsapp_marketing(self):
        print(f'Nome: {self.nome}')
        print(f'Telefone: {self.telefone}')
        print('=' *30)

lista_clientes = []

os.system('cls')
print('SOLICITANDO DADOS DE UM CLIENTE. ')
for i in range(3):
    dados = Cliente(
        nome = input('Informe seu nome: '),
        telefone = input('Informe seu telefone: '),
        email = input('Informe seu E-mail: '),
    )
    lista_clientes.append(dados)
    os.system('cls')

print('\nEXIBINDO DADOS. ')
for cliente in lista_clientes:
    cliente.mostrar_dados()

print('\nEXIBINDO EMAIL MARKETING. ')
for cliente in lista_clientes:
    cliente.email_marketing()

print('\nEXIBINDO WHATSAPP MARKETING. ')
for cliente in lista_clientes:
    cliente.whatsapp_marketing()