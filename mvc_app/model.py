class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class ProdutoModel:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, nome, preco):
        produto = Produto(nome, preco)
        self.produtos.append(produto)

    def listar_produtos(self):
        return self.produtos