alunos = {}

def cadastrar_aluno():
    nome = input("Digite o nome do aluno: ").title()
    if nome in alunos:
        print(f"Erro: O aluno {nome} já tem cadastro.")
        return
    
    idade = int(input("Digite a idade do aluno: "))
    alunos[nome] = {"idade": idade}
    print(f"{nome} foi cadastrado(a) com sucesso!")

def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    print("\n--- Lista de Alunos ---")
    for nome, dados in alunos.items():
        print(f"Nome: {nome}, Idade: {dados['idade']}")
    print("-" * 25)

def procurar_aluno():
    nome = input("Digite o nome do aluno que deseja buscar: ").title()
    if nome in alunos:
        dados = alunos[nome]
        print(f"\n----- Dados do Aluno -----")
        print(f"Nome: {nome}, Idade: {dados['idade']}")
        print("-" * 20)
    else:
        print(f"Não foi possível encontrar o aluno {nome}.")

def menu():
    while True:
        print("\n--- Menu ---")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno por nome")
        print("4 - Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            cadastrar_aluno()
        elif opcao == '2':
            listar_alunos()
        elif opcao == '3':
            procurar_aluno()
        elif opcao == '4':
            print("Finalizando programa.")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
