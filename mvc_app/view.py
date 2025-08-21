class ProdutoView:
    @staticmethod
    def mostrar_menu():
        print("\n=== Sistema de Produtos (MVC) ===")
        print("1. Adicionar produto")
        print("2. Listar produtos")
        print("3. Sair")

    @staticmethod
    def pedir_dados_produto():
        nome = input("Nome do produto: ")
        preco = float(input("Preço: "))
        return nome, preco

    @staticmethod
    def mostrar_produtos(produtos):
        print("\nLista de produtos:")
        if not produtos:
            print("Nenhum produto cadastrado.")
        else:
            for i, produto in enumerate(produtos, 1):
                print(f"{i}. {produto.nome} - R$ {produto.preco:.2f}")

    @staticmethod
    def mostrar_mensagem(msg):
        print(msg)