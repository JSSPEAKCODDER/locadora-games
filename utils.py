"""Funções auxiliares usadas por todos os módulos."""


def ler_texto(mensagem):
    """Pede um texto até o usuário digitar algo."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Campo obrigatório.")


def ler_inteiro(mensagem, minimo=0):
    """Pede um número inteiro maior ou igual ao mínimo."""
    while True:
        try:
            numero = int(input(mensagem))
            if numero >= minimo:
                return numero
            print(f"Digite um valor a partir de {minimo}.")
        except ValueError:
            print("Digite um número inteiro.")


def ler_preco(mensagem):
    """Pede um valor maior que zero (aceita vírgula)."""
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if 0 < valor <= 1000:
                return valor
            print("O valor deve ser maior que 0 e no máximo 1000.")
        except ValueError:
            print("Valor inválido.")


def buscar_por_id(lista, id_procurado):
    """Retorna o item com o id informado, ou None."""
    for item in lista:
        if item["id"] == id_procurado:
            return item
    return None


def gerar_id(lista):
    """Gera o próximo id (maior id atual + 1)."""
    maior = 0
    for item in lista:
        if item["id"] > maior:
            maior = item["id"]
    return maior + 1


def titulo(texto):
    print("\n" + "=" * 40)
    print(texto.center(40))
    print("=" * 40)
