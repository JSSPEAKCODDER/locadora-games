"""CRUD de clientes."""
import dados
import utils


def cpf_valido(cpf):
    """Regra simples: 11 dígitos numéricos."""
    return len(cpf) == 11 and cpf.isdigit()


def ler_cpf():
    while True:
        cpf = utils.ler_texto("CPF (11 números): ")
        if not cpf_valido(cpf):
            print("CPF inválido.")
        elif any(c["cpf"] == cpf for c in dados.clientes):
            print("CPF já cadastrado.")
        else:
            return cpf


def cadastrar():
    nome = utils.ler_texto("Nome: ")
    cpf = ler_cpf()
    idade = utils.ler_inteiro("Idade: ", 1)
    cliente = {"id": utils.gerar_id(dados.clientes), "nome": nome,
               "cpf": cpf, "idade": idade}
    dados.clientes.append(cliente)
    print(f"Cliente cadastrado com ID {cliente['id']}.")


def listar():
    if not dados.clientes:
        print("Nenhum cliente cadastrado.")
        return
    for c in dados.clientes:
        print(f"ID {c['id']} | {c['nome']} | CPF {c['cpf']} | {c['idade']} anos")


def alterar():
    listar()
    if not dados.clientes:
        return
    cliente = utils.buscar_por_id(dados.clientes, utils.ler_inteiro("ID do cliente: "))
    if cliente is None:
        print("Cliente não encontrado.")
        return
    cliente["nome"] = utils.ler_texto("Novo nome: ")
    cliente["idade"] = utils.ler_inteiro("Nova idade: ", 1)
    print("Cliente atualizado.")


def excluir():
    listar()
    if not dados.clientes:
        return
    cliente = utils.buscar_por_id(dados.clientes, utils.ler_inteiro("ID do cliente: "))
    if cliente is None:
        print("Cliente não encontrado.")
        return
    # Regra: não excluir quem está com jogo alugado
    for loc in dados.locacoes:
        if loc["cliente_id"] == cliente["id"] and loc["ativa"]:
            print("Cliente tem locação em aberto e não pode ser excluído.")
            return
    dados.clientes.remove(cliente)
    print("Cliente excluído.")


def menu():
    opcoes = {"1": cadastrar, "2": listar, "3": alterar, "4": excluir}
    while True:
        utils.titulo("CLIENTES")
        print("1 - Cadastrar\n2 - Consultar\n3 - Alterar\n4 - Excluir\n0 - Voltar")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao in opcoes:
            opcoes[opcao]()
        else:
            print("Opção inválida.")
