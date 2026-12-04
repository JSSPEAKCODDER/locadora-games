# Game House - Locadora de Games

Projeto AV2 da disciplina Coding (ADS - UNINASSAU), prof. Joseph Donald.

## Descrição e objetivo
Sistema de terminal em Python para controlar clientes, jogos e locações de uma locadora, evitando controle manual de estoque e cobranças.

## Funcionalidades
- Clientes: cadastro, consulta, alteração e exclusão
- Jogos: cadastro, consulta, alteração e exclusão
- Locações: aluguel, consulta e devolução com multa
- Relatório de totais e faturamento

## Regras de negócio
- CPF com 11 dígitos e sem repetição
- Cliente precisa ter a idade da classificação do jogo
- Máximo de 2 locações em aberto por cliente
- Não aluga jogo sem estoque
- Atraso: diária + R$ 2,00 por dia
- Não exclui cliente ou jogo com locação em aberto

## Como executar
Requer Python 3.8 ou superior.

    git clone URL_DO_REPOSITORIO
    cd NOME_DA_PASTA
    python app.py

Os dados ficam apenas em memória (listas) e se perdem ao sair.

## Organização
| Arquivo | Função |
|---|---|
| app.py | Menu principal |
| dados.py | Listas em memória |
| utils.py | Validações e funções comuns |
| clientes.py | CRUD de clientes |
| jogos.py | CRUD de jogos |
| locacoes.py | Locação, devolução e relatório |

## Uso de IA
Ferramenta utilizada: Claude

| Prompt | Objetivo | Resultado |
|---|---|---|
| "Explique passo a passo a função alugar() do arquivo locacoes.py e as regras de negócio que ela aplica" | Entender o funcionamento da locação | Explicação do fluxo da função e das regras de existência, estoque, idade e limite de locações |
| "Revise as validações de CPF, idade, preço e estoque e diga se há falhas" | Revisar as validações do sistema | Apontadas limitações em CPF, idade e estoque, e reaproveitamento de ID após exclusão |
| "Crie casos de teste para as regras de locação, com o resultado esperado de cada um" | Testar as regras de negócio | Oito casos de teste, com os resultados esperados |
| "Sugira uma melhoria simples no sistema e mostre o código, mantendo os dados só em memória" | Melhorar o sistema | Sugerida a limitação da idade do cliente a 120 anos, com o código |
| "defina o fluxo que devemos seguir na sequencia dos commits" | Aprender o fluxo de desenvolvimento colaborativo | Passo a passo com branches, commits e Pull Requests pelo site do GitHub |
| "gera o CRUD de jogos em Python (cadastrar, consultar, alterar e excluir), com dados em listas, validação de classificação, preço e estoque, e sem permitir excluir jogo alugado" | Gerar e conferir o CRUD de jogos | Código equivalente ao módulo jogos.py já gerado; nenhuma alteração necessária |
## Integrantes
Josias Costa Alves da Silva - 03364749
Samuel Henrique Costa Alves - 03365521

