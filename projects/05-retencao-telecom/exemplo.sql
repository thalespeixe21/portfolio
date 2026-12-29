-- Exemplo sintético, uma linha por bairro no mês. Compatível com SQLite e PostgreSQL.
WITH bairros(nome, base_inicial, saidas, reclamacoes, saidas_tecnicas) AS (
    VALUES
        ('Colinas', 1200, 36, 13, 8),
        ('Jardins',  450, 27, 39, 20),
        ('Mirante',  800, 16,  9, 4),
        ('Lagoa',    500, 20, 15, 10),
        ('Bosque',   600, 15,  8, 3)
)
SELECT nome,
       base_inicial,
       saidas,
       reclamacoes,
       saidas_tecnicas,
       ROUND(100.0 * saidas / NULLIF(base_inicial, 0), 1) AS cancelamento_pct
FROM bairros
ORDER BY cancelamento_pct DESC, nome;
