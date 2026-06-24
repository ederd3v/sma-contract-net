# -*- coding: utf-8 -*-
"""
Simulacao Multiagente — Alocacao Cooperativa de Tarefas (Contract Net Protocol)
Tema N3: Sistemas Multiagentes.

Cenario: um Despachante recebe pedidos de entrega em pontos de uma cidade (grid).
A cada pedido, abre uma licitacao (Call for Proposals); as Entregadoras disponiveis
respondem com um lance = distancia ate o ponto de coleta. O Despachante adjudica a
tarefa a entregadora de menor custo (leilao reverso). Demonstra comunicacao por
mensagens, negociacao, coordenacao e cooperacao descentralizada.

Roda em Python puro (sem dependencias). Para a versao visual, use o notebook no Colab.
    python3 simulacao.py
"""
import random

GRID = 20          # cidade GRID x GRID
N_ENTREGADORAS = 5
PASSOS = 300
PROB_PEDIDO = 0.30  # chance de surgir um novo pedido por passo
SEED = 42


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


class Entregadora:
    def __init__(self, uid):
        self.uid = uid
        self.pos = (random.randint(0, GRID - 1), random.randint(0, GRID - 1))
        self.tarefa = None          # ponto de coleta destino, ou None
        self.entregas = 0
        self.distancia_total = 0

    def fazer_lance(self, pedido):
        """PROPOSE: se disponivel, devolve o custo (distancia)."""
        if self.tarefa is not None:
            return None             # ocupada -> nao participa
        return manhattan(self.pos, pedido)

    def step(self):
        """Move 1 passo em direcao a tarefa (coordenacao de movimento)."""
        if self.tarefa is None:
            return
        x, y = self.pos
        tx, ty = self.tarefa
        nx = x + (1 if tx > x else -1 if tx < x else 0)
        ny = y + (1 if ty > y else -1 if ty < y else 0)
        self.pos = (nx, ny)
        self.distancia_total += 1
        if self.pos == self.tarefa:
            self.entregas += 1      # entrega concluida
            self.tarefa = None


class Despachante:
    def __init__(self, entregadoras):
        self.entregadoras = entregadoras
        self.fila = []              # pedidos aguardando

    def novo_pedido(self):
        self.fila.append((random.randint(0, GRID - 1), random.randint(0, GRID - 1)))

    def licitar(self):
        """Contract Net: tenta adjudicar cada pedido da fila ao melhor lance."""
        restantes = []
        for pedido in self.fila:
            lances = []
            for ag in self.entregadoras:
                custo = ag.fazer_lance(pedido)
                if custo is not None:
                    lances.append((custo, ag))
            if not lances:
                restantes.append(pedido)        # ninguem livre: re-tenta depois
                continue
            custo, vencedora = min(lances, key=lambda t: t[0])  # ACCEPT-PROPOSAL
            vencedora.tarefa = pedido
        self.fila = restantes


def main():
    random.seed(SEED)
    entregadoras = [Entregadora(i) for i in range(N_ENTREGADORAS)]
    despachante = Despachante(entregadoras)

    for t in range(PASSOS):
        if random.random() < PROB_PEDIDO:
            despachante.novo_pedido()
        despachante.licitar()
        for ag in entregadoras:
            ag.step()

    total_entregas = sum(a.entregas for a in entregadoras)
    total_dist = sum(a.distancia_total for a in entregadoras)
    print("=" * 52)
    print(" Simulacao Multiagente — Contract Net Protocol")
    print("=" * 52)
    print(f" Passos simulados......: {PASSOS}")
    print(f" Frota (entregadoras)..: {N_ENTREGADORAS}")
    print(f" Entregas concluidas...: {total_entregas}")
    print(f" Pedidos na fila (fim).: {len(despachante.fila)}")
    if total_entregas:
        print(f" Distancia media/entrega: {total_dist / total_entregas:.2f}")
    print("-" * 52)
    for a in entregadoras:
        print(f"  Entregadora {a.uid}: {a.entregas} entregas | "
              f"{a.distancia_total} passos percorridos")
    print("=" * 52)


if __name__ == "__main__":
    main()
