# Sistema de Gerenciamento de Biblioteca

# Lista para armazenar os livros
livros = []

def adicionar_livro(titulo, autor):
    """Adiciona um livro à biblioteca."""
    livro = (titulo, autor)  # Tupla representando um livro
    livros.append(livro)
    print(f'Livro "{titulo}" adicionado com sucesso!')

def listar_livros():
    """Lista todos os livros na biblioteca."""
    if not livros:
        print("Nenhum livro na biblioteca.")
        return
    print("Livros disponíveis na biblioteca:")
    for i, (titulo, autor) in enumerate(livros, start=1):
        print(f"{i}. {titulo} - Autor: {autor}")

def buscar_livro(titulo):
    """Busca um livro pelo título."""
    for livro in livros:
        if livro[0].lower() == titulo.lower():
            print(f'Livro encontrado: "{livro[0]}" - Autor: {livro[1]}')
            return
    print(f'Livro "{titulo}" não encontrado.')

def remover_livro(titulo):
    """Remove um livro pelo título."""
    global livros
    livros = [livro for livro in livros if livro[0].lower() != titulo.lower()]
    print(f'Livro "{titulo}" removido com sucesso!' if any(livro[0].lower() == titulo.lower() for livro in livros) else f'Livro "{titulo}" não encontrado.')

def menu():
    """Exibe o menu da aplicação."""
    while True:
        print("\n--- Menu da Biblioteca ---")
        print("1. Adicionar livro")
        print("2. Listar livros")
        print("3. Buscar livro")
        print("4. Remover livro")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            titulo = input("Digite o título do livro: ")
            autor = input("Digite o autor do livro: ")
            adicionar_livro(titulo, autor)
        elif opcao == '2':
            listar_livros()
        elif opcao == '3':
            titulo = input("Digite o título do livro a ser buscado: ")
            buscar_livro(titulo)
        elif opcao == '4':
            titulo = input("Digite o título do livro a ser removido: ")
            remover_livro(titulo)
        elif opcao == '5':
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Iniciando o menu
menu()