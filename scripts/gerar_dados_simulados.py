"""Gera a receita SIMULADA de cada rota por mês em data/simulado."""
import random
from pathlib import Path

import pandas as pd

random.seed(2026)
meses = []

for arquivo in sorted(Path("data/bruto").glob("vra_*.csv")):
    voos = pd.read_csv(arquivo, sep=";", skiprows=1, dtype=str)
    voos = voos[voos["Situação Voo"] == "REALIZADO"]

    rotas = voos.groupby(["ICAO Empresa Aérea", "ICAO Aeródromo Origem", "ICAO Aeródromo Destino"]).size().reset_index()
    rotas.columns = ["icao_companhia", "icao_origem", "icao_destino", "voos_realizados"]

    rotas["mes"] = arquivo.stem[-6:]
    rotas["valor_por_voo"] = [random.randint(30000, 90000) for _ in range(len(rotas))]
    rotas["receita_simulada"] = rotas["voos_realizados"] * rotas["valor_por_voo"]
    meses.append(rotas)

Path("data/simulado").mkdir(exist_ok=True)
pd.concat(meses).to_csv("data/simulado/receita.csv", index=False)
