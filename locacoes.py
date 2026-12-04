"""Locação, devolução e relatório."""
import dados
import utils

LIMITE_POR_CLIENTE = 2
MULTA_POR_DIA = 2.00


def contar_ativas(cliente_id):
    total = 0
    for loc in dados.locacoes:
        if loc["cliente_id"] == cliente_id and loc["ativa"]:
            total += 1
    return total


def alugar():
    if not dados.clientes or not dados.jogos:
        print("Cadastre pelo menos um cliente e um jogo antes.")
        return
    cliente = utils.buscar_por_id(dados.clientes, utils.ler_inteiro("ID do cliente: "))
    jogo = utils.buscar_por_id(dados.jogos, utils.ler_inteiro("ID do jogo: "))
    if cliente is None or jogo is None:
        print("Cliente ou jogo não encontrado.")
    elif jogo["estoque"] == 0:
        print("Jogo sem unidades disponíveis.")
    elif cliente["idade"] < jogo["classificacao"]:
        print("Cliente não tem a idade mínima para este jogo.")
    elif contar_ativas(cliente["id"]) >= LIMITE_POR_CLIENTE:
        print(f"Limite de {LIMITE_POR_CLIENTE} locações em aberto atingido.")
    else:
        dias = utils.ler_inteiro("Quantos dias? ", 1)
        loc = {"id": utils.gerar_id(dados.locacoes), "cliente_id": cliente["id"],
               "jogo_id": jogo["id"], "dias": dias, "preco": jogo["preco"],
               "total": dias * jogo["preco"], "ativa": True}
        dados.locacoes.append(loc)
        jogo["estoque"] -= 1
        print(f"Locação {loc['id']} registrada. Total: R$ {loc['total']:.2f}")


def listar():
    if not dados.locacoes:
        print("Nenhuma locação registrada.")
        return
    for loc in dados.locacoes:
        # Cliente ou jogo podem ter sido excluídos depois da devolução
        cliente = utils.buscar_por_id(dados.clientes, loc["cliente_id"])
        jogo = utils.buscar_por_id(dados.jogos, loc["jogo_id"])
        nome = cliente["nome"] if cliente else "(excluído)"
        titulo_jogo = jogo["titulo"] if jogo else "(excluído)"
        status = "Em aberto" if loc["ativa"] else "Devolvida"
        print(f"ID {loc['id']} | {nome} | {titulo_jogo} | "
              f"{loc['dias']} dia(s) | R$ {loc['total']:.2f} | {status}")


def devolver():
    listar()
    if not dados.locacoes:
        return
    loc = utils.buscar_por_id(dados.locacoes, utils.ler_inteiro("ID da locação: "))
    if loc is None or not loc["ativa"]:
        print("Locação em aberto não encontrada.")
        return
    usados = utils.ler_inteiro("Dias que o cliente ficou com o jogo: ", 1)
    atraso = max(0, usados - loc["dias"])
    multa = atraso * (loc["preco"] + MULTA_POR_DIA)
    loc["total"] += multa
    loc["ativa"] = False
    jogo = utils.buscar_por_id(dados.jogos, loc["jogo_id"])
    jogo["estoque"] += 1
    print(f"Atraso: {atraso} dia(s) | Acréscimo: R$ {multa:.2f}")
    print(f"Total a pagar: R$ {loc['total']:.2f}")


def relatorio():
    abertas = 0
    faturamento = 0
    for loc in dados.locacoes:
        if loc["ativa"]:
            abertas += 1
        else:
            faturamento += loc["total"]
    utils.titulo("RELATÓRIO")
    print(f"Clientes: {len(dados.clientes)}")
    print(f"Jogos: {len(dados.jogos)}")
    print(f"Locações em aberto: {abertas}")
    print(f"Faturamento (devolvidas): R$ {faturamento:.2f}")


def menu():
    opcoes = {"1": alugar, "2": listar, "3": devolver}
    while True:
        utils.titulo("LOCAÇÕES")
        print("1 - Alugar\n2 - Consultar\n3 - Devolver\n0 - Voltar")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao in opcoes:
            opcoes[opcao]()
        else:
            print("Opção inválida.")
