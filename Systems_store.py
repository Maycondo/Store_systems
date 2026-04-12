
# Sistema de loja simples em Python
produtos = [
    {"nome": "Coca-Cola", "codigo": 1, "preco": 5.0, "estoque": 10},
    {"nome": "Salgadinho", "codigo": 4, "preco": 3.5, "estoque": 20},
    {"nome": "Chocolate", "codigo": 5, "preco": 6.0, "estoque": 15},
    {"nome": "Água", "codigo": 6, "preco": 2.0, "estoque": 30},
    {"nome": "Suco", "codigo": 7, "preco": 3.0, "estoque": 12},
    {"nome": "Macarrão", "codigo": 8, "preco": 7.0, "estoque": 25},
    {"nome": "Arroz", "codigo": 9, "preco": 10.0, "estoque": 20},
    {"nome": "Feijão", "codigo": 10, "preco": 8.0, "estoque": 18},
    {"nome": "Leite", "codigo": 11, "preco": 5.5, "estoque": 15},
    {"nome": "Café", "codigo": 12, "preco": 9.0, "estoque": 10},
    {"nome": "Biscoito", "codigo": 13, "preco": 2.5, "estoque": 25},
    {"nome": "Sorvete", "codigo": 14, "preco": 12.0, "estoque": 10},
    {"nome": "Pão", "codigo": 15, "preco": 1.0, "estoque": 50},
    {"nome": "Ovos", "codigo": 16, "preco": 15.0, "estoque": 12}
]

# Função para exibir o painel de controle
def painel_de_controle():
    while True:
        print(30 * "-")
        print("Bem-vindo à loja de sistemas!🛒📦")
        print(30 * "-")
        print()

        print("1 - Listar produtos")
        print("2 - Comprar produto")
        print("3 - Sair")

        escolha = input("Escolha uma opção: ")
       
        if escolha == "1":
            listar_produtos()
            print("\n")
        elif escolha == "2":
            print("\n")
            comprar_produto()
        elif escolha == "3":
            print("\n")
            print("Obrigado por usar a loja de sistemas!")
            break
        else:
            print("Opcao invalida. Tente novamente.")


# Função para listar os produtos
def listar_produtos():
    print("\nProdutos disponíveis:")
    for produto in produtos:
        print(26 * "-")
        print(f"Nome: {produto['nome']},\nCódigo: {produto['codigo']},\nPreço: R${produto['preco']:.2f}, Estoque: {produto['estoque']} {5 * '|'}" )

# Função para comprar um produto
def comprar_produto():
    total = 0.0

    while True:
        codigo = int(input("Digite o código do produto que deseja comprar: "))  
        # Se o código for 0, finalizar a compra
        if codigo == 0:
            break 

        quantidade = int(input("Digite a quantidade que deseja comprar: "))
        
        # Verificar se o produto existe e se há estoque suficiente
        for produto in produtos:
            if produto["codigo"] == codigo:
                # Verificar se há estoque suficiente para a quantidade desejada
                if produto["estoque"] >= quantidade:
                    subtotal = produto["preco"] * quantidade
                    total += subtotal
                    produto["estoque"] -= quantidade
                    print("\n")
                    print(30 * "-")
                    print(f"Compra realizada com sucesso!")
                    print(30 * "-")
                    print(f"Produto: {produto['nome']}\nQuantidade: {quantidade}\nSubtotal: R${subtotal:.2f}")
                else:
                    print("Estoque insuficiente!")
                break
        else:
            print("Produto não encontrado.")
         
        # Se a compra for finalizada, verificar se o total é maior que 50 para aplicar desconto
    if total > 50:
        desconto = total * 0.10
        total -= desconto
        print(f"Parabéns! Você ganhou um desconto de 10%.")
    print(f"O total da sua compra é: R${total:.2f}.")
    print(30 * "-")


painel_de_controle()