from model import ProdutoModel
from view import ProdutoView

class ProdutoController:
    def __init__(self):
        self.model = ProdutoModel()
        self.view = ProdutoView()

    def executar(self):
        while True:
            self.view.mostrar_menu()
            opcao = input("Escolha: ")

            if opcao == "1":
                nome, preco = self.view.pedir_dados_produto()
                self.model.adicionar_produto(nome, preco)
                self.view.mostrar_mensagem("Produto adicionado com sucesso!")
            
            elif opcao == "2":
                produtos = self.model.listar_produtos()
                self.view.mostrar_produtos(produtos)

            elif opcao == "3":
                self.view.mostrar_mensagem("Saindo do sistema...")
                break

            else:
                self.view.mostrar_mensagem("Opção inválida!")