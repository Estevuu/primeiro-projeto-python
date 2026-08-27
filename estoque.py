# Básico
produtos = [] 

nome = input("Nome do produto: ")
preco = float(input("Preço do produto: "))
estoque = int(input("Quantidade em estoque: "))

produto = {
    "nome": nome,
    "preco": preco,
    "estoque": estoque
}

produtos.append(produto)
# MENU
while True:
    menu = input("""
=============== Loja =================
1 - Ver Produtos
2- Consultar Produtos
3 - Adicionar Produtos
4 - Alterar Estoque
5 - Sair
""")
    if menu == "1":
        for produto in produtos:
            print(f"""
Nome: {produto['nome']}
Preço: R${produto['preco']}
Estoque: {produto['estoque']}
""")
    elif menu == "2":
        nome_buscado = input("Qual produto você está procurando? ")
        encontrado = False

        for produto in produtos:
            if nome_buscado == produto["nome"]:
                print("Produto encontrado!")
                print(f"""Nome: {produto['nome']}
Preco: R${produto['preco']}
Estoque: {produto['estoque']}""")
                encontrado = True

        if encontrado == False:
            print("Produto não encontrado.")

    elif menu == "3": 
        nome = input("Qual nome do Produto? ")
        preco = float(input("Qual o preço do produto? "))
        estoque = int(input("Qual a quantidade? "))

        produto = {
            "nome": nome, 
            "preco": preco, 
            "estoque": estoque
        }
        produtos.append(produto)
        print("Você escolheu adicionar produtos.")
    elif menu == "4":
        nome_buscado = input("Qual produto deseja alterar? ")
        encontrado = False
        for produto in produtos:
            if nome_buscado == produto["nome"]:
                print("Produto encontrado!")
                novo_estoque = int(input("Qual será a nova quantidade em estoque? "))
                produto["estoque"] = novo_estoque
                encontrado = True
        if encontrado == False:
            print("Produto não encontrado.")
    elif menu == "5":
        print("Sistema encerrado.")
        break
    else:
        print("Opção Inválida.")

