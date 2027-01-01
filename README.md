# Alta temporada nos aeroportos

Projeto de portfólio sobre os voos no Brasil em dezembro e janeiro, comparados com o restante do ano, usando dados da ANAC e o Microsoft Fabric. Período: dezembro de 2024 a janeiro de 2026.

## Estado atual

Em desenvolvimento. Por enquanto, o repositório tem só a etapa de ingestão.

| Etapa | Situação |
|---|---|
| Download dos voos e dos aeroportos | Pronto |
| Dados simulados de gerentes, acessos e receita | Pronto |
| Warehouse no Fabric: staging, modelo estrela e SCD2 | A fazer |
| Segurança: RLS, CLS, OLS e mascaramento dinâmico | A fazer |
| Modelo semântico e relatório no Power BI | A fazer |
| Visual com globo 3D das rotas | A fazer |

## O que é real e o que é simulado

| Dado | Origem | Tipo |
|---|---|---|
| Voos, horários, rotas e situação | [ANAC, Voo Regular Ativo (VRA)](https://www.gov.br/anac/pt-br/assuntos/dados-e-estatisticas/historico-de-voos) | Real |
| Nome e coordenadas dos aeroportos | [OurAirports](https://ourairports.com/data/), domínio público | Real |
| Gerentes, contatos e cargos | `dados_simulados/` | **Simulado** |
| Usuários e acessos por companhia | `dados_simulados/acessos.csv` | **Simulado** |
| Receita | `scripts/gerar_dados_simulados.py` | **Simulado** |

A receita parte da quantidade real de voos de cada rota, mas o valor médio por voo é inventado. Nenhum valor representa as companhias citadas.

## Como baixar os dados

Requer Python 3.10 ou mais recente. Rode os comandos na raiz do projeto.

```
pip install -r requirements.txt
python scripts/baixar_vra.py
python scripts/gerar_dados_simulados.py
```

O primeiro script baixa cerca de 180 MB para `data/bruto/`. O site da ANAC cai com frequência, então ele tenta de novo sozinho e, se for executado outra vez, pula os arquivos que já existem. O segundo cria a receita simulada em `data/simulado/`.

A pasta `data/` fica fora do Git.

### Formato dos arquivos do VRA

- A primeira linha traz a data de atualização; o cabeçalho está na segunda.
- O separador é `;` e a codificação é UTF-8 com BOM.
- Data ausente vem como o texto `null`.
- Algumas datas trazem fração de segundo.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `scripts/` | Download da ANAC e geração da receita simulada |
| `dados_simulados/` | Cadastro fictício de gerentes, em duas cargas, e acessos por companhia |
| `data/` | Dados locais, não versionados |
