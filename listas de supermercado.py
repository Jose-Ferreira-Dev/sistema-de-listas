lista_basica = ["Arroz", "Feijão", "Macarrão", "Sal"]
lista_Veg_Leg = ["Batata", "Cenoura", "Alface", "Beterraba"]
lista_prod_limp = ["Cif", "Detergente", "Sabão em pedra", "Cloro"]

# Laço infinito para o código rodar até o usuário decidir sair:
while True:

    question = input(
        "Selecione uma opção: " "Inserir(I), Apagar(A), Listar(L), Sair(S): "
    ).upper()

    # Bloco para Inserir itens na lista:
    match question:
        case "I":
            print(
                "Lista 1 - Básica\n"
                "Lista 2 - Vegetais e Legumes\n"
                "Lista 3 - Produto de Limpeza\n"
            )
            inserir = input("Digite uma lista para inserir um índice: ")
            try:
                inserir_int = int(inserir)
                if inserir_int < 1 or inserir_int > 3:
                    print("ERRO! Você deve digitar um número correpondente à lista!")
                    continue
                match inserir_int:
                    case 1:
                        print("Itens da lista Básica:\n")
                        for indice, item in enumerate(lista_basica):
                            print(f"Indice: {indice}, Item: {item}")
                        novo_item = input(
                            "Digite o nome do item para adicionar na lista ou (S) para sair: "
                        )
                        if novo_item.upper() == "S":
                            print("Saindo...")
                            continue
                        if novo_item == "" or novo_item.isdigit():
                            print("ERRO! Você digitou um número ou não digitou nada!")
                            continue
                        lista_basica.append(novo_item)
                        print(f"Item {novo_item} adicionado com sucesso!")
                    case 2:
                        print("Itens da lista de Vegetais e Legumes:\n")
                        for indice, item in enumerate(lista_Veg_Leg):
                            print(f"Indice: {indice}, Item: {item}")
                        novo_item = input(
                            "Digite o nome do item para adicionar na lista ou (S) para sair: "
                        )
                        if novo_item.upper() == "S":
                            print("Saindo...")
                            continue
                        if novo_item == "" or novo_item.isdigit():
                            print("ERRO! Você digitou um número ou não digitou nada!")
                            continue
                        lista_Veg_Leg.append(novo_item)
                        print(f"Item {novo_item} adicionado com sucesso!")
                    case 3:
                        print("Itens da lista de Produtos de Limpeza:\n")
                        for indice, item in enumerate(lista_prod_limp):
                            print(f"Indice: {indice}, Item: {item}")
                        novo_item = input(
                            "Digite o nome do item para adicionar na lista ou (S) para sair: "
                        )
                        if novo_item.upper() == "S":
                            print("Saindo...")
                            continue
                        if novo_item == "" or novo_item.isdigit():
                            print("ERRO! Você digitou um número ou não digitou nada!")
                            continue
                        lista_prod_limp.append(novo_item)
                        print(f"Item {novo_item} adicionado com sucesso!")
            except ValueError:
                print("ERRO! Você deve digitar um número correspondente à lista!")
                continue

        # Bloco para Apagar itens na lista:
        case "A":
            print(
                "Lista 1 - Básica\n"
                "Lista 2 - Vegetais e Legumes\n"
                "Lista 3 - Produto de Limpeza\n"
            )
            apagar = input("Digite uma lista para apagar um índice: ")
            try:
                apagar_int = int(apagar)
                if apagar_int < 1 or apagar_int > 3:
                    print("ERRO! Você deve digitar um número correpondente à lista!")
                    continue
                match apagar_int:
                    case 1:
                        print("Itens da lista Básica:\n")
                        for indice, item in enumerate(lista_basica):
                            print(f"Indice: {indice}, Item: {item}")
                        selecao = input(
                            "Digite um índice para apagar ou (S) para sair: "
                        )
                        if selecao.upper() == "S":
                            print("Saindo...")
                            continue
                        try:
                            selecao_int = int(selecao)
                            # Verifica se o índice existe na lista
                            if 0 <= selecao_int < len(lista_basica):
                                removido = lista_basica.pop(selecao_int)
                                print(f"Item {removido} foi removido com sucesso!")
                            else:
                                print("ERRO! Índice não existe.")
                                continue
                        except ValueError:
                            print("ERRO! Você deve digitar um número de índice!")
                    case 2:
                        print("Itens da lista Vegetais e Legumes:\n")
                        for indice, item in enumerate(lista_Veg_Leg):
                            print(f"Indice: {indice}, Item: {item}")
                        selecao = input(
                            "Digite um índice para apagar ou (S) para sair: "
                        )
                        if selecao.upper() == "S":
                            print("Saindo...")
                            continue
                        try:
                            selecao_int = int(selecao)

                            # Verifica se o índice existe na lista
                            if 0 <= selecao_int < len(lista_Veg_Leg):
                                removido = lista_Veg_Leg.pop(selecao_int)
                                print(f"Item {removido} foi removido com sucesso!")
                            else:
                                print("ERRO! Índice não existe.")
                                continue
                        except ValueError:
                            print("ERRO! Você deve digitar um número de índice!")
                    case 3:
                        print("Itens da lista Produto de Limpeza:\n")
                        for indice, item in enumerate(lista_prod_limp):
                            print(f"Indice: {indice}, Item: {item}")
                        selecao = input(
                            "Digite um índice para apagar ou (S) para sair: "
                        )
                        if selecao.upper() == "S":
                            print("Saindo...")
                            continue
                        try:
                            selecao_int = int(selecao)
                            # Verifica se o índice existe na lista
                            if 0 <= selecao_int < len(lista_prod_limp):
                                removido = lista_prod_limp.pop(selecao_int)
                                print(f"Item {removido} foi removido com sucesso!")
                            else:
                                print("ERRO! Índice não existe.")
                                continue
                        except ValueError:
                            print("ERRO! Você deve digitar um número de índice!")
            except ValueError:
                print("ERRO! Você deve digitar um número correspondente à lista!")
                continue

        # Bloco para Listar itens na lista:
        case "L":
            selection = input(
                "Lista 1 - Básica\n"
                "Lista 2 - Vegetais e Legumes\n"
                "Lista 3 - Produto de Limpeza\n"
            )
            try:
                selection_int = int(selection)
                if selection_int < 1 or selection_int > 3:
                    print("ERRO! Você deve digitar um número correpondente à lista!")
                    continue
                match selection_int:
                    case 1:
                        print("Itens da lista Básica:\n")
                        for indice, item in enumerate(lista_basica):
                            print(f"Indice: {indice}, Item: {item}")
                    case 2:
                        print("Itens da lista Básica:\n")
                        for indice, item in enumerate(lista_Veg_Leg):
                            print(f"Indice: {indice}, Item: {item}")
                    case 3:
                        print("Itens da lista Básica:\n")
                        for indice, item in enumerate(lista_prod_limp):
                            print(f"Indice: {indice}, Item: {item}")
                    case "S":
                        print("Saindo...")
                        break
            except ValueError:
                print("ERRO! Você deve digitar um número correspondente à lista!")
                continue
        case "S":
            print("Saindo...")
            break
        case "":
            print("Opção inválida")
            continue
