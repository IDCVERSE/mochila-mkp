from pulp import LpProblem, LpMaximize, LpVariable, lpSum, LpStatus, value, PULP_CBC_CMD
from instancias import B, L, n, valores, capital, mao_obra

# ── DADOS ────────────────────────────────────────────────────────────────────

# Monta a lista de projetos com seus atributos
projetos = [
    {
        "id":       i + 1,       # número do projeto (1 a 28)
        "valor":    valores[i],  # retorno se selecionado
        "capital":  capital[i],  # custo de capital
        "mao_obra": mao_obra[i]  # custo de mão de obra
    }
    for i in range(n)
]

# Extrai apenas os IDs para o PuLP criar as variáveis de decisão
ids = [item["id"] for item in projetos]

# ── MODELO ───────────────────────────────────────────────────────────────────

# Cria o modelo informando que o objetivo é maximizar
max_moch = LpProblem("Mochila_Multidimensional", LpMaximize)

# ── VARIÁVEIS DE DECISÃO ─────────────────────────────────────────────────────

# Cria uma variável binária por projeto: 1 = selecionado, 0 = descartado
selecionar = LpVariable.dicts("selecionar", ids, cat="Binary")

# ── OBJETIVO ─────────────────────────────────────────────────────────────────

# Define o que maximizar: soma do retorno dos projetos selecionados
max_moch += lpSum(item["valor"] * selecionar[item["id"]] for item in projetos)

# ── RESTRIÇÕES ───────────────────────────────────────────────────────────────

# Soma do capital dos projetos selecionados não pode ultrapassar B
max_moch += lpSum(item["capital"]  * selecionar[item["id"]] for item in projetos) <= B, "Capital"

# Soma da mão de obra dos projetos selecionados não pode ultrapassar L
max_moch += lpSum(item["mao_obra"] * selecionar[item["id"]] for item in projetos) <= L, "Mao_Obra"

# ── RESOLVER ─────────────────────────────────────────────────────────────────

# Aciona o solver CBC (msg=0 oculta os logs técnicos)
max_moch.solve(PULP_CBC_CMD(msg=0))

# ── RESULTADOS ───────────────────────────────────────────────────────────────

# Filtra os projetos onde o solver definiu selecionar[id] = 1
selecionados   = [item for item in projetos if value(selecionar[item["id"]]) == 1]

# Soma o capital e mão de obra consumidos pelos projetos selecionados
capital_usado  = sum(item["capital"]  for item in selecionados)
mao_obra_usada = sum(item["mao_obra"] for item in selecionados)

# Exibe o resultado final
print(f"Status  : {LpStatus[max_moch.status]}")
print(f"Retorno : {int(value(max_moch.objective))}")
print(f"Projetos: {[item['id'] for item in selecionados]}")
print(f"Capital : {capital_usado}/{B}  |  Mão de obra: {mao_obra_usada}/{L}")
