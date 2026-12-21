"""Ordena padarias por potencial para receber FYS. Uso: python priorizar.py"""
import csv
from pathlib import Path

PASTA = Path(__file__).parent


def pontuar(p):
    """Soma de 0 a 100. Os pesos são uma hipótese inicial, não um dado da marca."""
    fluxo = int(p["fluxo_diario"])
    pontos = 30 if fluxo >= 500 else 20 if fluxo >= 300 else 10
    pontos += 25 if p["vende_almoco_lanche"] == "sim" else 0
    pontos += 20 if p["geladeira_com_espaco"] == "sim" else 0
    pontos += 15 if p["procura_zero"] == "sim" else 0
    pontos += 10 if p["ja_vende_fys"] == "nao" else 0
    return pontos


def acao(pontos):
    if pontos >= 75:
        return "Falar primeiro"
    if pontos >= 50:
        return "Falar em seguida"
    return "Deixar para depois"


with open(PASTA / "padarias-ficticias.csv", encoding="utf-8") as arquivo:
    padarias = [(pontuar(p), p["padaria"]) for p in csv.DictReader(arquivo)]

linhas = ["| Posição | Padaria | Pontos | Ação |", "|---|---|---|---|"]
for posicao, (pontos, nome) in enumerate(sorted(padarias, key=lambda x: -x[0]), 1):
    linhas.append(f"| {posicao} | {nome} | {pontos} | {acao(pontos)} |")

tabela = "\n".join(linhas)
(PASTA / "resultado.md").write_text(
    "# Resultado da priorização\n\nPadarias fictícias, criadas só para o teste.\n\n" + tabela + "\n",
    encoding="utf-8",
)
print(tabela)
