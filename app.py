import os
import time

cadastro = []


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def titulo(txt):
    print("=" * 50)
    print(f"{txt}".center(50))
    print("=" * 50)


def menu():
    limpar_tela()
    titulo("SISTEMA DE CADASTRO")

    print("1 - Cadastrar Item")
    print("2 - Listar Itens")
    print("3 - Remover Item")
    print("4 - Sair")

    opc = input("\nEscolha uma opção: ")
    return opc


def cadastrar():
    limpar_tela()
    titulo("CADASTRO DE ITEM")

    item = input("Digite o nome do item: ").strip()

    if not item:
        print("\n⚠️ O nome não pode ser vazio!")
    else:
        cadastro.append(item)
        print(f"\n✔️ '{item}' cadastrado com sucesso!")

    time.sleep(2)


def listar():
    limpar_tela()
    titulo("ITENS CADASTRADOS")

    if not cadastro:
        print("Nenhum item cadastrado ainda.")
    else:
        for i, item in enumerate(cadastro, start=1):
            print(f"{i}. {item}")

    input("\nPressione ENTER para voltar...")


def remover():
    limpar_tela()
    titulo("REMOVER ITEM")

    if not cadastro:
        print("Nenhum item para remover.")
        time.sleep(2)
        return

    listar()

    try:
        num = int(input("\nDigite o número do item para remover: "))
        if 1 <= num <= len(cadastro):
            removido = cadastro.pop(num - 1)
            print(f"\n✔️ '{removido}' removido com sucesso!")
        else:
            print("\n⚠️ Número inválido!")
    except ValueError:
        print("\n⚠️ Entrada inválida!")

    time.sleep(2)


def main():
    while True:
        opc = menu()

        if opc == "1":
            cadastrar()
        elif opc == "2":
            listar()
        elif opc == "3":
            remover()
        elif opc == "4":
            limpar_tela()
            print("Saindo... Até a próxima!")
            break
        else:
            print("\n⚠️ Opção inválida!")
            time.sleep(2)


if __name__ == "__main__":
    main()
