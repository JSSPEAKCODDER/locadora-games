"""Ponto de entrada do sistema. Execute: python app.py"""
import clientes
import jogos
import locacoes
import utils


def main():
    opcoes = {"1": clientes.menu, "2": jogos.menu,
              "3": locacoes.menu, "4": locacoes.relatorio}
    while True:
        utils.titulo("GAME HOUSE - LOCADORA")
        print("1 - Gerenciar Clientes")
        print("2 - Gerenciar Jogos")
        print("3 - Locações")
        print("4 - Relatórios")
        print("0 - Sair do Sistema")
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "0":
            print("Até logo!")
            break
        if opcao in opcoes:
            opcoes[opcao]()
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
