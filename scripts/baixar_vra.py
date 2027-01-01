"""Baixa os voos da ANAC (VRA) e o cadastro de aeroportos para data/bruto."""
import time
from pathlib import Path

import requests

ANAC = "https://sistemas.anac.gov.br/dadosabertos/Voos e operações aéreas/Voo Regular Ativo (VRA)"
AEROPORTOS = "https://davidmegginson.github.io/ourairports-data/airports.csv"
PASTA = Path("data/bruto")

MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho",
         "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

PERIODO = [(2024, 12)] + [(2025, mes) for mes in range(1, 13)] + [(2026, 1)]


def baixar(url, destino):
    if destino.exists():
        print(destino.name, "já existe")
        return
    for tentativa in range(15):
        try:
            resposta = requests.get(url, timeout=10)
            resposta.raise_for_status()
            destino.write_bytes(resposta.content)
            print(destino.name, "baixado")
            return
        except requests.RequestException:
            time.sleep(3)
    raise SystemExit(f"Não consegui baixar {url}")


PASTA.mkdir(parents=True, exist_ok=True)

for ano, mes in PERIODO:
    url = f"{ANAC}/{ano}/{mes:02d} - {MESES[mes - 1]}/VRA_{ano}{mes}.csv"
    baixar(url, PASTA / f"vra_{ano}{mes:02d}.csv")

baixar(AEROPORTOS, PASTA / "aeroportos.csv")
