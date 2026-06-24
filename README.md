# Sistemas Multiagentes — Alocação Cooperativa de Tarefas (Contract Net Protocol)

Demonstração prática (MVP) do seminário **N3 — Sistemas Multiagentes** da disciplina de
Inteligência Artificial (Engenharia de Software, Prof. Claudinei Dias / Ney).

**Equipe:** Eder Zerek Duarte · José Lucas Fonseca · Sidney Oliveira · Max Maul Buzzarello

## O que é

Uma simulação multiagente de **logística de entregas urbanas** governada pelo
**Contract Net Protocol (CNP)**:

1. Um agente **Despachante** recebe pedidos de entrega em pontos aleatórios de uma cidade
   (grade `GRID x GRID`).
2. A cada pedido, abre uma **licitação** (*Call for Proposals*).
3. Cada **Entregadora** disponível responde com um **lance** = distância de Manhattan até o
   ponto de coleta (*Propose*).
4. O Despachante adjudica a tarefa à entregadora de **menor custo** (*Accept-Proposal*,
   leilão reverso).

Demonstra, de forma mensurável, os conceitos de **comunicação por mensagens, negociação,
coordenação e cooperação descentralizada** — sem nenhum controle central.

## Como rodar

Python puro, sem dependências:

```bash
python3 simulacao.py
```

Saída esperada (exemplo):

```
 Entregas concluidas...: 90
 Pedidos na fila (fim).: 0
 Distancia media/entrega: 5.33
```

### Google Colab

Abra o notebook e execute todas as células: **`simulacao_colab.ipynb`**.

## Parâmetros (topo de `simulacao.py`)

| Constante | Significado |
|-----------|-------------|
| `GRID` | Tamanho da cidade (grade GRID x GRID) |
| `N_ENTREGADORAS` | Tamanho da frota de agentes entregadores |
| `PASSOS` | Número de passos de simulação |
| `PROB_PEDIDO` | Probabilidade de surgir um novo pedido por passo |

## Conceitos de Sistemas Multiagentes demonstrados

- **Autonomia / decisão local** — cada entregadora decide seu próprio lance.
- **Negociação** — leilão reverso entre os agentes (Contract Net Protocol, Smith 1980).
- **Coordenação** — o protocolo impede que dois agentes atendam o mesmo pedido.
- **Cooperação descentralizada** — eficiência global emerge sem controlador central.

## Referência

SMITH, R. G. *The Contract Net Protocol: High-Level Communication and Control in a
Distributed Problem Solver.* IEEE Transactions on Computers, v. C-29, n. 12, 1980.
