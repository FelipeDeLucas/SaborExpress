# importação de blibliotecas
import os
import sqlite3

def inicializador_banco():
    """ 
    Função para inicializar o banco de dados SQLite e criar a tabela de restaurantes, se não existir.
    """

    conn = sqlite3.connect('restaurantes.db')
    cursor = conn.cursor()

    # Criar tabela se não existir
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS restaurantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            ativo BOOLEAN NOT NULL DEFAULT 0
        )
    ''')

    # Inserir dados iniciais apenas se a tabela estiver vazia
    cursor.execute('SELECT COUNT(*) FROM restaurantes')
    count = cursor.fetchone()[0]

    if count == 0:
        restaurantes_iniciais = [
            ('Praça', 'Japonesa', False),
            ('Pizza Suprema', 'Pizza', True),
            ('Cantina', 'Italiano', False)
        ]

        cursor.executemany('''
            INSERT INTO restaurantes (nome, categoria, ativo) VALUES (?, ?, ?)
        ''', restaurantes_iniciais)

    conn.commit()
    conn.close()

def exibir_nome_do_programa():
    """
    Função para exibir o nome do programa.
    """
    print(""" Sabor express""")


def exibir_opcoes():
    """
    Função para exibir as opções do menu.
    """
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Excluir restaurante')
    print('5. Sair\n')


def finalizar_app():
    """
    Função para finalizar o aplicativo.
    """
    exibir_subtitulo('Finalizando o app\n')
    

def voltar_ao_menu_principal():
    """
    Função para voltar ao menu principal.
    """
    input('\nDigite uma tecla para voltar ao menu principal')
    main()


def opcao_invalida():
    """
    Função para exibir mensagem de opção inválida.
    """
    print('Opção inválida!\n')
    voltar_ao_menu_principal()


def exibir_subtitulo(texto):
    """
    Função para exibir um subtítulo formatado.
    """
    os.system('cls')  # Limpa a tela do terminal apenas no Windows
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_novo_restaurante():
    """
    Função para cadastrar um novo restaurante no banco de dados.

    inputs:
    - nome: Nome do restaurante
    - categoria: Categoria do restaurante

    Outputs:
    - Adiciona um novo restaurante ao banco de dados.

    """

    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante: ')
    categoria = input('Digite a categoria do restaurante {nome_do_restaurante}: ')

    try:
        conn = sqlite3.connect('restaurantes.db')
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO restaurantes (nome, categoria, ativo) VALUES (?, ?, ?)
        ''', (nome_do_restaurante, categoria, False))

        conn.commit()
        conn.close()

        print(f'Restaurante {nome_do_restaurante} cadastrado com sucesso!')

    except sqlite3.Error as e:
        print(f'Erro ao cadastrar restaurante: {e}')


    voltar_ao_menu_principal()



def alternar_estado_do_restaurante():
    """
    Função para alternar o estado (ativo/inativo) de um restaurante no banco de dados.
    
    """

    exibir_subtitulo('Alternando estado do restaurante\n')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')

    try:
        conn = sqlite3.connect('restaurantes.db')
        cursor = conn.cursor()

        # Verificar se o restaurante existe e busca seu estado atual
        cursor.execute('SELECT ativo FROM restaurantes WHERE nome = ?', (nome_restaurante,))
        resultado = cursor.fetchone()

        if resultado is not None:
            estado_atual = resultado[0]
            novo_estado = not estado_atual

            # Atualizar o estado do restaurante
            cursor.execute('UPDATE restaurantes SET ativo = ? WHERE nome = ?', (novo_estado, nome_restaurante))

            conn.commit()

            mensagem = f'O restaurante {nome_restaurante} foi ativado.' if novo_estado else f'O restaurante {nome_restaurante} foi desativado.'
        else:
            print(f'O restaurante {nome_restaurante} não foi encontrado.\n')

        conn.close()

    except sqlite3.Error as e:
        print(f'Erro ao alterar estado do restaurante: {e}')    

    voltar_ao_menu_principal()



def excluir_restaurante():
    """
    Função para excluir um restaurante do banco de dados.

    """
    exibir_subtitulo('Excluir restaurante\n')

    # Primeiro, listar os restaurantes disponíveis
    try:
        conn = sqlite3.connect('restaurantes.db')
        cursor = conn.cursor()

        cursor.execute('SELECT nome, categoria From restaurantes ORDER BY nome')
        restaurantes = cursor.fetchall()

        if restaurantes:
            print('Restaurantes cadastrados:')
            print('-' * 40 )
            for restaurante in restaurantes:
                print(f'Nome: {restaurante[0]}, Categoria: {restaurante[1]}')
            print()

            nome_restaurante = input('Digite o nome do restaurante que deseja excluir: ')

            # Verificar se o restaurante existe
            cursor.execute('SELECT id FROM restaurantes WHERE nome = ?', (nome_restaurante,))
            resultado = cursor.fetchone()  

            if resultado is not None:
                confirmacao = input(f'Tem certeza que deseja excluir o restaurante {nome_restaurante}? (s/n): ')
               
                if confirmacao.lower() == 's':
                    cursor.execute('DELETE FROM restaurantes WHERE nome = ?', (nome_restaurante,))
                    conn.commit()
                    print(f'Restaurante {nome_restaurante} excluído com sucesso!\n')
                else:
                    print('Operação de exclusão cancelada.\n')
            else:
                print(f'O restaurante {nome_restaurante} não foi encontrado.\n')
        else:
            print('Nenhum restaurante cadastrado.\n')

        conn.close()

    except sqlite3.Error as e:
        print(f'Erro ao excluir restaurante: {e}')

    voltar_ao_menu_principal()


def listar_restaurantes():
    """
    Função para listar os restaurantes cadastrados no banco de dados.
    """

    exibir_subtitulo('Listagem de Restaurantes\n')

    try:
        conn = sqlite3.connect('restaurantes.db')
        cursor = conn.cursor()

        cursor.execute('SELECT nome, categoria, ativo FROM restaurantes ORDER BY nome')
        restaurantes = cursor.fetchall()

        if restaurantes:
            print(f'{"nome_restaurante".ljust(21)} | {"categoria".ljust(20)} | Status')
            print('-' * 65)
            for restaurante in restaurantes:
                nome = restaurante[0]
                categoria = restaurante[1]
                ativo = 'Ativado' if restaurante[2] else 'Inativo'
                print(f'{nome.ljust(21)} | {categoria.ljust(20)} | {ativo}')
        else:
            print('Nenhum restaurante cadastrado.\n')

        conn.close()

    except sqlite3.Error as e:
        print(f'Erro ao listar restaurantes: {e}')

    voltar_ao_menu_principal()

def escolher_opcao():
    """
    Função para escolher a opção do menu.
    """
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_do_restaurante()
        elif opcao_escolhida == 4:
            excluir_restaurante()
        elif opcao_escolhida == 5:
            finalizar_app()
        else:
            opcao_invalida()
    except ValueError:
        opcao_invalida()


def main():
    """
    Função principal do programa.
    """
    inicializador_banco()
    os.system('cls')  # Limpa a tela do terminal apenas no Windows
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()