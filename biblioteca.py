def exibir_menu():
    print("\n=== MENU BIBLIOTECA ===")
    print("1. Adicionar livro")
    print("2. Listar livros")
    print("3. Remover livro")
    print("4. Atualizar quantidade de livros")
    print("5. Registrar empréstimo")
    print("6. Exibir histórico de empréstimos")
    print("7. Sair")

def adicionar_livro(biblioteca):
    titulo = input("Título do livro: ").strip()
    if titulo in biblioteca:
        print("❌ Este livro já está cadastrado.")
        return
    autor = input("Autor: ").strip()
    try:
        quantidade = int(input("Quantidade de exemplares: "))
    except ValueError:
        print("❌ Quantidade inválida.")
        return

    biblioteca[titulo] = {"autor": autor, "quantidade": quantidade}
    print(f"✅ Livro '{titulo}' adicionado com sucesso!")

def listar_livros(biblioteca):
    if not biblioteca:
        print("📚 Nenhum livro cadastrado.")
        return
    print("\n=== LIVROS CADASTRADOS ===")
    for titulo in sorted(biblioteca):
        info = biblioteca[titulo]
        print(f"{titulo} - {info['autor']} - {info['quantidade']} disponíveis")

def remover_livro(biblioteca):
    titulo = input("Título do livro a remover: ").strip()
    if titulo in biblioteca:
        del biblioteca[titulo]
        print(f"✅ Livro '{titulo}' removido com sucesso!")
    else:
        print("❌ Livro não encontrado.")

def atualizar_quantidade(biblioteca):
    titulo = input("Título do livro: ").strip()
    if titulo in biblioteca:
        try:
            nova_qtd = int(input("Nova quantidade de exemplares: "))
            biblioteca[titulo]["quantidade"] = nova_qtd
            print("✅ Quantidade atualizada com sucesso!")
        except ValueError:
            print("❌ Quantidade inválida.")
    else:
        print("❌ Livro não encontrado.")

def registrar_emprestimo(biblioteca, historico):
    titulo = input("Título do livro: ").strip()
    if titulo not in biblioteca:
        print("❌ Livro não encontrado.")
        return
    try:
        qtd_emprestada = int(input("Quantidade a emprestar: "))
    except ValueError:
        print("❌ Quantidade inválida.")
        return

    if qtd_emprestada <= 0:
        print("❌ Quantidade deve ser maior que zero.")
        return

    if biblioteca[titulo]["quantidade"] >= qtd_emprestada:
        biblioteca[titulo]["quantidade"] -= qtd_emprestada
        historico.append({"titulo": titulo, "quantidade": qtd_emprestada})
        print(f"✅ Empréstimo registrado: {qtd_emprestada} exemplar(es) de '{titulo}'.")
    else:
        print("❌ Não há exemplares suficientes disponíveis.")

def exibir_historico(historico):
    if not historico:
        print("📖 Nenhum empréstimo registrado.")
        return
    print("\n=== HISTÓRICO DE EMPRÉSTIMOS ===")
    for emprestimo in historico:
        print(f"{emprestimo['titulo']} - {emprestimo['quantidade']} exemplar(es)")

def main():
    biblioteca = {}
    historico = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_livro(biblioteca)
        elif opcao == "2":
            listar_livros(biblioteca)
        elif opcao == "3":
            remover_livro(biblioteca)
        elif opcao == "4":
            atualizar_quantidade(biblioteca)
        elif opcao == "5":
            registrar_emprestimo(biblioteca, historico)
        elif opcao == "6":
            exibir_historico(historico)
        elif opcao == "7":
            print("👋 Saindo do sistema... Até logo!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
