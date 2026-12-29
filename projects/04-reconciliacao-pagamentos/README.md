[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 04

# Conciliação de pagamentos

**Quais pedidos explicam a diferença entre o valor esperado e o recebido?**

Python · pandas · SQL

Comparar apenas os totais dos relatórios de venda e pagamento dificultava descobrir qual transação precisava ser investigada.

## Resultado na operação

O financeiro conseguiu localizar a origem de divergências e apresentar as transações correspondentes às plataformas para regularização.

## Como executei

Normalizei identificadores de pedidos e cruzei o histórico de vendas com os registros das plataformas. Separei pedidos ausentes, diferenças de valor e possíveis duplicidades de reembolso. Usei os registros para investigar os repasses.

[Motor de conciliação](sample-code/reconciliation_engine.py) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Conferência de repasses com divergências por pedido](../../demo/imagens/04.png)

Filtre as pendências e abra um pedido. Na demonstração, o esperado é a venda menos os reembolsos, sem taxas. Dois reembolsos do mesmo pedido são somados antes da comparação.

## Como investiguei as diferenças

1. Padronizei os códigos dos pedidos para comparar extratos com formatos diferentes.
2. Separei os registros localizados em apenas uma das fontes dos que aparecem nas duas com valores divergentes.
3. Analisei os eventos de cada pedido antes de classificar uma possível duplicidade ou levar a diferença à plataforma.

O [código de referência](sample-code/reconciliation_engine.py) ilustra a comparação entre origens, a análise de duplicidades e a geração de um resumo.

### Confira no exemplo

Na tela, **P-102** tem uma venda de R$ 180 e dois reembolsos legítimos de R$ 20 e R$ 10. Somar os reembolsos por pedido antes da comparação evita repetir a venda. O esperado e o recebido ficam em R$ 150.

Depois de filtrar **Só pendências**, o P-103 tem uma diferença de R$ 20 e o P-104 ainda não tem repasse identificado. Os R$ 110 indicam o que conferir. Uma diferença pode ser explicada por prazo ou regra de liquidação e, isoladamente, não comprova perda financeira.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **04 · Conciliação de pagamentos**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
