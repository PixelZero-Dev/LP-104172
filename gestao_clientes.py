from dataclasses import dataclass
import os
os.system('cls')

# ONDE OS DAODS SERÃO SALVOS.
ARQUIVO = 'gestao_clientes.csv'

# CLASSE PARA DEFINIR TODOS OS DADOS DE UM CLIENTE.
@dataclass
class Cliente:
    nome: str
    email: str
    telefone: int

# FUNÇÃO PARA SALVAR OS DADOS DOS CLIENTES NO ARQUIVO GESTÃO_CLIENTES.CSV.
def salvar_cliente():
    try:
        print('\n== CADASTRAR CLIENTE ==')
        cadastrar = Cliente(
            nome=input('Digite seu nome: '),
            email=input('Digite seu e-mail: '),
            telefone=input('Digite seu telefone: ')
        )
    except ValueError:
        print('Algum dado informado não está correto, tente novamente!')

    with open(ARQUIVO, 'a') as arquivo_clientes:
        arquivo_clientes.write(f'{cadastrar.nome}, {cadastrar.email}, {cadastrar.telefone}\n')
    print('CLiente cadastrado com sucesso! ')
# FUNÇÃO PARA ACESSAR OS DADOS DE TODOS OS CLIENTES NO ARQUIVO GESTÃO_CLIENTES.CSV
def mostrar_todos_clientes():
    try:
        print('\n== TODOS OS CLIENTES ==')
        lista_clientes = []
        with open(ARQUIVO, 'r') as arquivo_clientes:
            for linha in arquivo_clientes:
                nome, email, telefone = linha.strip().split(',')
                lista_clientes.append(Cliente(nome, email, telefone))
        for cliente in lista_clientes:
            print(f'Nome: {cliente.nome}')
            print(f'E-mail: {cliente.email}')
            print(f'Telefone: {cliente.telefone}')
            print('-' *60)
    except FileNotFoundError:
        print('Não foram inseridos dados.')
# MENU DO PROGRAMA.
while True:
    print('''
=== GESTÃO DE CLIENTES ===
1   -   CADASTRAR CLIENTE
2   -   EXIBIR TODOS OS CLIENTES
3   -   SAIR
''')
    try:
        opcao = int(input('Digite a opção desejada: '))

        print()
        match opcao:
            case 1:
                salvar_cliente()
            case 2:
                mostrar_todos_clientes()
            case 3:
                exit()
            case _:
                print('\nOpção inválida, tente novamente!')
    except ValueError:
        print('Digite apenas um numero, tente novamente.')

    input('Pressione uma tecla para continuar...')
    os.system('cls')
