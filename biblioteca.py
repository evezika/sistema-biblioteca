# SISTEMA DE CADASTRO DE BIBLIOTECA
import json #importa-se o módulo, que irá salvar os dados

livros = [] #lista/matriz que irá armazenar todos os livros = banco de dados temporário

# --------------------------------------------------
# FUNÇÃO PARA CARREGAR OS LIVROS
# --------------------------------------------------

def carregar_livros(): #Criamos uma função chamada carregar_livros
    global livros #função vai trabalhar com a variável livros criada fora dela.

    try: #Tentamos executar o código.
        arquivo = open("livros.json", "r", encoding="utf-8") #Abrimos o arquivo livros.json para leitura; r = read
        livros = json.load(arquivo) #Pegamos os dados que estão no JSON e colocamos dentro da nossa lista.
        arquivo.close() #Fechamos o arquivo.

    except FileNotFoundError:
        livros = []


# --------------------------------------------------
# FUNÇÃO PARA SALVAR OS LIVROS
# --------------------------------------------------

def salvar_livros(): #Criamos uma função específica para salvar.
    arquivo = open("livros.json", "w", encoding="utf-8") #Abrimos o arquivo para escrita; w = write
    json.dump(livros, arquivo, ensure_ascii=False, indent=4) #Essa linha transforma nossa lista de dicionários em JSON e salva no arquivo.
    arquivo.close()


# --------------------------------------------------
# FUNÇÃO PARA CADASTRAR UM LIVRO
# --------------------------------------------------

def cadastrar_livro(): #Criamos a função responsável pelo cadastro.

    print("\n--- CADASTRO DE LIVRO ---")

    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    ano = int(input("Informe o ano de publicação: "))

    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "disponivel": "Sim"
    }

    livros.append(livro) #append() adiciona o livro ao final da lista.

    salvar_livros() #Salvamos imediatamente a alteração no JSON.
    print("\n")
    print("Livro cadastrado com sucesso no sistema!")
    print("\n")


# --------------------------------------------------
# FUNÇÃO PARA LISTAR OS LIVROS
# --------------------------------------------------

def listar_livros():

    print("\n LISTAGEM DE LIVROS ")

    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        print("-------------------------")
        print("Título:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Ano:", livro["ano"])
        print("Disponível:", livro["disponivel"])
        print("\n")


# --------------------------------------------------
# FUNÇÃO PARA BUSCAR LIVRO
# --------------------------------------------------

def buscar_livro():

    print("\n--- BUSCAR LIVRO ---")

    termo = input("Digite o título ou autor que deseja buscar: ")

    encontrado = False

    for livro in livros:

        if termo.lower() in livro["titulo"].lower() or termo.lower() in livro["autor"].lower():

            print("-------------------------")
            print("Título:", livro["titulo"])
            print("Autor:", livro["autor"])
            print("Ano:", livro["ano"])
            print("Disponível:", livro["disponivel"])

            encontrado = True
            print("\n")

    if encontrado == False:
        print("Nenhum livro encontrado.")
        print("\n")


# --------------------------------------------------
# FUNÇÃO PARA EMPRESTAR UM LIVRO
# --------------------------------------------------

def emprestar_livro():

    print("\n--- EMPRESTAR LIVRO ---")

    titulo = input("Digite o título do livro: ")

    for livro in livros:

        if livro["titulo"].lower() == titulo.lower():

            if livro["disponivel"] == "Sim":

                livro["disponivel"] = "Não"

                salvar_livros()

                print("Livro emprestado com sucesso!")

            else:
                print("Este livro já está emprestado.")

            return

    print("Livro não encontrado.")
    print("\n")


# --------------------------------------------------
# FUNÇÃO PARA DEVOLVER UM LIVRO
# --------------------------------------------------

def devolver_livro():

    print("\n--- DEVOLVER LIVRO ---")

    titulo = input("Digite o título do livro: ")

    for livro in livros:

        if livro["titulo"].lower() == titulo.lower():

            if livro["disponivel"] == "Não":

                livro["disponivel"] = "Sim"

                salvar_livros()

                print("Livro devolvido com sucesso!")

            else:
                print("Este livro já está disponível.")

            return

    print("Livro não encontrado.")
    print("\n")


# --------------------------------------------------
# FUNÇÃO PARA CONTAR O ACERVO
# --------------------------------------------------

def contador_acervo():

    total = len(livros)
    disponiveis = 0
    emprestados = 0

    for livro in livros:

        if livro["disponivel"] == "Sim":
            disponiveis += 1
        else:
            emprestados += 1

    print("\n--- CONTADOR DO ACERVO ---")
    print("Total de livros:", total)
    print("Livros disponíveis:", disponiveis)
    print("Livros emprestados:", emprestados)


# --------------------------------------------------
# FUNÇÃO PARA ORDENAR OS LIVROS
# --------------------------------------------------

def ordenar_livros():

    print("\n--- ORDENAR LIVROS ---")
    print("1 - Ordenar por título")
    print("2 - Ordenar por ano")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        livros.sort(key=lambda livro: livro["titulo"].lower())
        print("Livros ordenados por título.")

    elif opcao == "2":

        livros.sort(key=lambda livro: livro["ano"])
        print("Livros ordenados por ano.")

    else:
        print("Opção inválida.")

    salvar_livros()


# --------------------------------------------------
# FUNÇÃO PARA REMOVER LIVRO
# --------------------------------------------------

def remover_livro():

    print("\n--- REMOVER LIVRO ---")

    titulo = input("Digite o título do livro que deseja remover: ")

    for livro in livros:

        if livro["titulo"].lower() == titulo.lower():

            livros.remove(livro)

            salvar_livros()

            print("Livro removido com sucesso!")
            return

    print("Livro não encontrado.")


# --------------------------------------------------
# MENU PRINCIPAL
# --------------------------------------------------

def menu():

    while True:

        print("==============================")
        print("\n")
        print("SISTEMA DE BIBLIOTECA")
        print("\n")
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Buscar livro")
        print("4 - Emprestar livro")
        print("5 - Devolver livro")
        print("6 - Contador do acervo")
        print("7 - Ordenar livros")
        print("8 - Remover livro")
        print("9 - Sair do sistema")
        print("\n")
        print("==============================")

        opcao = input("Digite uma opção: ")

        if opcao == "1":
            cadastrar_livro()

        elif opcao == "2":
            listar_livros()

        elif opcao == "3":
            buscar_livro()

        elif opcao == "4":
            emprestar_livro()

        elif opcao == "5":
            devolver_livro()

        elif opcao == "6":
            contador_acervo()

        elif opcao == "7":
            ordenar_livros()

        elif opcao == "8":
            remover_livro()

        elif opcao == "9":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida. Tente novamente.")


# --------------------------------------------------
# INÍCIO DO PROGRAMA
# --------------------------------------------------

carregar_livros()
menu()