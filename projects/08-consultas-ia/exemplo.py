"""Consulta ilustrativa de indicadores. Sem banco, rede, agente ou modelo conectado."""

# Valores fictícios em reais inteiros para um único período de referência.
DADOS = [("Loja", 45000, 2200), ("Clube", 31000, 1000), ("Cursos", 17000, 800)]


def consultar(indicador):
    bruto = sum(venda for _, venda, _ in DADOS)
    devolvido = sum(reembolso for _, _, reembolso in DADOS)
    opcoes = {
        "vendas": bruto,
        "reembolsos": devolvido,
        "apos_reembolsos": bruto - devolvido,
    }
    if indicador not in opcoes:
        raise ValueError("Indicador fora do catálogo.")
    return {"indicador": indicador, "moeda": "BRL", "valor": opcoes[indicador]}


if __name__ == "__main__":
    for nome in ("vendas", "reembolsos", "apos_reembolsos"):
        print(consultar(nome))
