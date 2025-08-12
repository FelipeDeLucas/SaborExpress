# Importação de bibliotecas necessárias
import os

# Lista de dicionários representando os restaurantes
restaurantes = [
    {'nome': 'Praça', 'categoria': 'Japonesa', 'ativo': False},
    {'nome': 'Pizza Suprema', 'categoria': 'Pizzaria', 'ativo': True},
    {'nome': 'Cantina', 'categoria': 'Italiano', 'ativo': False}
]

def exibir_nome_do_programa():
    print(""" Sabor express""")

def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4.Sair\n')

def finalizar_app():
    exibir_subtitulo('Finalizando o app\n')

def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar ao menu principal')
    main()

def opcao_invalida():
    print('Opção inválida!\n')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    os.system('cls') # Limpa a tela do terminal apenas no Windows
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def escolher_opcao():
    """Função para escolher uma opção do menu"""
    try:
        opcao_escolhida = int(input('Escolha a opção desejada: '))

        if opcao_escolhida == 1:
           # print('Opção 1 escolhida!\n')
           # voltar_ao_menu_principal
             cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
           # print('Opção 2 escolhida!\n')
            listar_restaurantes()
            #voltar_ao_menu_principal()
        elif opcao_escolhida == 3:
           # print('Opção 3 escolhida!\n')
            alternar_estado_do_restaurante()
        elif opcao_escolhida == 4:
           # print('Opção 4 escolhida!\n')
            finalizar_app()
        else:
            opcao_invalida()    
    except:
        opcao_invalida()

def main():
    """Função principal do programa"""
    os.system('cls')  # Limpa a tela do terminal apenas no Windows
    exibir_nome_do_programa()
    exibir_subtitulo('Menu Principal')
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()

def cadastrar_novo_restaurante():
    """
    Função para cadastrar um novo restaurante
    
    Inputs:
    - Nome do restaurante
    - Categoria

    Outputs:
    - Adiciona um novo restaurante à Lista de restaurantes
    """

    exibir_subtitulo('Cadasro de novos restaurantes\n')
    nome_do_restaurante = input(f'Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}:  ')
    dados_do_restaurante = {
        'nome': nome_do_restaurante,
        'categoria': categoria,
        'ativo': False
    }
    restaurantes.append(dados_do_restaurante)
    print(f'Restaurante {nome_do_restaurante} cadastrado com sucesso!\n')

    voltar_ao_menu_principal()


def listar_restaurantes():
    """
    Função para listar os restaurantes cadastrados
    
    Inputs:
    - Nenhum

    Outputs:
    - Exibe a lista de restaurantes
    """
    
    exibir_subtitulo('Listagem de Restaurantes\n')
    if len(restaurantes) == 0:
        print('Nenhum restaurante cadastrado.\n')
    else:
        print(f'{'nome_restaurante'.ljust(21)} | {'categoria'.ljust(20)} | Status')
        for restaurante in restaurantes:
            nome_restaurante = restaurante['nome']
            categoria = restaurante['categoria']
            ativo = 'Ativado' if restaurante['ativo'] else 'Inativo'
            print(f'{nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')
    
    voltar_ao_menu_principal()

def alternar_estado_do_restaurante():
    """ Função para alternar o estado de um restaurante(ativo/inativo) """

    exibir_subtitulo('Alternando estado do restaurante\n')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_do_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_do_restaurante} foi ativado.' if restaurante['ativo'] else f'O restaurante {nome_do_restaurante} foi desativado.'
            print(mensagem)


    if not restaurante_encontrado:
        print(f'O restaurante {nome_do_restaurante} não foi encontrado.\n')

    voltar_ao_menu_principal()
    



    
    