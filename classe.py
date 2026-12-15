class Livro:
    def __init__(self, nome: str, ano: int, preco: float, data_cadastro: str):
        self.nome = nome
        self.ano = ano
        self.preco = preco
        self.data_cadastro = data_cadastro

    def __str__(self) -> str:
        return (
            f"Nome: {self.nome} | Ano: {self.ano} | "
            f"Preço: R$ {self.preco:.2f} | Cadastro: {self.data_cadastro}"
        )


class Categoria(Livro):
    def __init__(
        self,
        nome: str,
        ano: int,
        preco: float,
        data_cadastro: str,
        categoria: str,
    ):
        super().__init__(nome, ano, preco, data_cadastro)
        self.categoria = categoria

    def __str__(self) -> str:
        return f"[{self.categoria}] {super().__str__()}"