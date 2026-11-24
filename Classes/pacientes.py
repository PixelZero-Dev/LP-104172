from dataclasses import dataclass
import os
os.system('cls')

# CRIE UMA CLASSE PARA UM PACIENTE.
# DADOS: NOME, IDADE, TELEFONE, ENDEREÇO.

@dataclass
class Paciente:
    nome: str
    idade: int
    telefone: str
    endereco: str

    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}')
        print(f'Telefone: {self.telefone}')
        print(f'Endereço: {self.endereco}')
        print('='*30)

    def nome_e_idade(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}')
        print('='*30)

    def nome_e_telefone(self):
        print(f'Nome: {self.nome}')
        print(f'Telefone: {self.telefone}')
        print('='*30)

lista_pacientes = []

os.system('cls')
print('SOLICITANDO DADOS DE UM CLIENTE. ')
for i in range(1):
    dados = Paciente(
        nome = input('Informe seu nome: '),
        idade = int(input('Informe sua idade: ')),
        telefone = input('Informe seu telefone: '),
        endereco = input('Informe seu endereço: '),
    )
    lista_pacientes.append(dados)
    os.system('cls')

print('\nEXIBINDO DADOS DO PACIENTE. ')
for paciente in lista_pacientes:
    paciente.mostrar_dados()

print('\nEXIBINDO NOME E IDADE DOS PACIENTES. ')
for paciente in lista_pacientes:
    paciente.nome_e_idade()

print('\nEXIBINDO NOME E TELEFONE DOS PACIENTES. ')
for paciente in lista_pacientes:
    paciente.nome_e_telefone()