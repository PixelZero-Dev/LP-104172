from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Cliente:
# Nome da Variavel : Tipo de Variavel
    nome: str
    idade: int
    altura: float
    peso: float

lista_clientes = []

print('SOLICITANDO DADOS DE DOIS CLIENTES. ')
for i in range(3):
    dados_do_cliente = Cliente(
        nome = input('Informe seu nome: '),
        idade = int(input('Informe sua idade: ')),
        altura = float(input('Informe sua altura: ')),
        peso = float(input('Informe seu peso: ')),
    )
    lista_clientes.append(dados_do_cliente)

print('\nEXIBINDO DADOS')
for cliente in lista_clientes:
    print(f'Nome: {cliente.nome}')
    print(f'Idade: {cliente.idade}')
    print(f'Idade: {cliente.altura}')
    print(f'Peso: {cliente.peso}')
    print('=' *15)