from classe import Categoria


class GerenciadorLivros:
    def __init__(self):
        self.livros: list[Categoria] = []

    def criar(self):
        print("\n--- Cadastrar Livro ---")
        nome = input("Nome do livro: ").strip()
        ano = int(input("Ano de publicação: "))
        preco = float(input("Preço (ex: 49.90): ").replace(",", "."))
        data_cadastro = input("Data de cadastro (ex: 14/12/2026): ").strip()
        categoria = input("Categoria: ").strip()

        livro = Categoria(nome, ano, preco, data_cadastro, categoria)
        self.livros.append(livro)
        print("Livro cadastrado com sucesso!")

    def listar(self):
        print("\n--- Lista de Livros ---")
        if not self.livros:
            print("Nenhum livro cadastrado.")
            return

        for indice, livro in enumerate(self.livros, start=1):
            print(f"{indice}. {livro}")

    def atualizar(self):
        self.listar()
        if not self.livros:
            return

        try:
            idx = int(input("\nDigite o número do livro para atualizar: ")) - 1
            if idx < 0 or idx >= len(self.livros):
                print("Número inválido.")
                return
        except ValueError:
            print("Digite um número válido.")
            return

        livro = self.livros[idx]
        print("\nDeixe em branco para manter o valor atual:")

        novo_nome = input(f"Nome ({livro.nome}): ").strip()
        novo_ano = input(f"Ano ({livro.ano}): ").strip()
        novo_preco = input(f"Preço ({livro.preco:.2f}): ").strip()
        nova_data = input(f"Data de cadastro ({livro.data_cadastro}): ").strip()
        nova_categoria = input(f"Categoria ({livro.categoria}): ").strip()

        if novo_nome:
            livro.nome = novo_nome
        if novo_ano:
            livro.ano = int(novo_ano)
        if novo_preco:
            livro.preco = float(novo_preco.replace(",", "."))
        if nova_data:
            livro.data_cadastro = nova_data
        if nova_categoria:
            livro.categoria = nova_categoria

        print("Livro atualizado com sucesso!")

    def excluir(self):
        self.listar()
        if not self.livros:
            return

        try:
            idx = int(input("\nDigite o número do livro para excluir: ")) - 1
            if idx < 0 or idx >= len(self.livros):
                print("Número inválido.")
                return
        except ValueError:
            print("Digite um número válido.")
            return

        removido = self.livros.pop(idx)
        print(f"Livro '{removido.nome}' removido com sucesso!")


def menu():
    gerenciador = GerenciadorLivros()

    while True:
        print("\n=== CRUD DE LIVROS ===")
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Atualizar livro")
        print("4 - Excluir livro")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            gerenciador.criar()
        elif opcao == "2":
            gerenciador.listar()
        elif opcao == "3":
            gerenciador.atualizar()
        elif opcao == "4":
            gerenciador.excluir()
        elif opcao == "0":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()