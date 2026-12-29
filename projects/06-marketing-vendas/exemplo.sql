-- Exemplo sintético de atribuição única. Valores em reais.
-- Agregar contatos e custos no mesmo nível evita multiplicar o gasto por lead.
WITH gastos(campanha, valor) AS (
    VALUES ('Busca', 5400), ('Vídeo', 4800), ('Social', 3600), ('Retorno', 2700)
),
crm(campanha, leads, vendas) AS (
    VALUES ('Busca', 180, 30), ('Vídeo', 400, 12),
           ('Social', 180, 18), ('Retorno', 90, 18)
)
SELECT campanha, leads, vendas, valor,
       ROUND(100.0 * vendas / NULLIF(leads, 0), 1) AS conversao_pct,
       ROUND(1.0 * valor / NULLIF(leads, 0), 2) AS custo_por_lead,
       ROUND(1.0 * valor / NULLIF(vendas, 0), 2) AS custo_por_venda
FROM gastos
JOIN crm USING (campanha)
ORDER BY custo_por_venda, campanha;
