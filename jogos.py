"""CRUD de jogos."""
import dados
import utils

CLASSIFICACOES = [0, 10, 12, 14, 16, 18]


def ler_classificacao():
    while True:
        valor = utils.ler_inteiro("Classificação (0, 10, 12, 14, 16, 18): ")
        if valor in CLASSIFICACOES:
            return valor
        print("Classificação inválida.")


def preencher(jogo):
    """Lê os dados do jogo (usado no cadastro e na alteração)."""
    jogo["titulo"] = utils.ler_texto("Título: ")
    jogo["plataforma"] = utils.ler_texto("Plataforma: ")
    jogo["classificacao"] = ler_classificacao()
    jogo["preco"] = utils.ler_preco("Preço da diária: R$ ")


def cadastrar():
    jogo = {"id": utils.gerar_id(dados.jogos)}
    preencher(jogo)
    jogo["estoque"] = utils.ler_inteiro("Unidades disponíveis: ")
    dados.jogos.append(jogo)
    print(f"Jogo cadastrado com ID {jogo['id']}.")


def listar():
    if not dados.jogos:
        print("Nenhum jogo cadastrado.")
        return
    for j in dados.jogos:
        print(f"ID {j['id']} | {j['titulo']} ({j['plataforma']}) | "
              f"{j['classificacao']}+ | R$ {j['preco']:.2f}/dia | "
              f"Disponíveis: {j['estoque']}")


def selecionar():
    """Mostra os jogos e devolve o escolhido, ou None."""
    listar()
    if not dados.jogos:
        return None
    jogo = utils.buscar_por_id(dados.jogos, utils.ler_inteiro("ID do jogo: "))
    if jogo is None:
        print("Jogo não encontrado.")
    return jogo


def alterar():
    jogo = selecionar()
    if jogo is None:
        return
    preencher(jogo)
    jogo["estoque"] = utils.ler_inteiro("Unidades disponíveis: ")
    print("Jogo atualizado.")


def excluir():
    jogo = selecionar()
    if jogo is None:
        return
    # Regra: não excluir jogo que está alugado
    for loc in dados.locacoes:
        if loc["jogo_id"] == jogo["id"] and loc["ativa"]:
            print("Jogo está alugado e não pode ser excluído.")
            return
    dados.jogos.remove(jogo)
    print("Jogo excluído.")


def menu():
    opcoes = {"1": cadastrar, "2": listar, "3": alterar, "4": excluir}
    while True:
        utils.titulo("JOGOS")
        print("1 - Cadastrar\n2 - Consultar\n3 - Alterar\n4 - Excluir\n0 - Voltar")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao in opcoes:
            opcoes[opcao]()
        else:
            print("Opção inválida.")
