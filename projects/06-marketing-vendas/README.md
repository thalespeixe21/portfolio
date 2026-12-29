[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 06

# Campanhas e vendas

**Qual campanha traz contatos que chegam a comprar?**

Power BI · GA4 · CRM · Mídia paga

O custo por contato sozinho dizia pouco sobre o que acontecia depois que o comercial recebia o lead.

## Resultado na operação

Os times passaram a comparar a captação de contatos com as vendas efetivas e a consultar o desempenho das campanhas na rotina de decisão.

## Como executei

Integrei informações de mídia e CRM para acompanhar o caminho do anúncio até a venda. Trabalhei também no rastreamento de eventos e consolidei os indicadores de marketing e vendas em painéis.

[Cálculo demonstrativo de custos](exemplo.sql) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Comparação entre custo por contato e por venda](../../demo/imagens/06.png)

Mude a ordenação entre custo por lead e custo por venda. A demonstração atribui cada venda a uma campanha e considera apenas o investimento em mídia.

## Como comparei os canais

Ao combinar dados de mídia com os do CRM, é importante evitar que uma mesma despesa seja repetida a cada contato atribuído à campanha. A [consulta de exemplo](exemplo.sql) parte de duas tabelas agregadas por campanha e calcula o custo por lead e por venda.

| Campanha fictícia | Custo por lead | Custo de mídia por venda |
|---|---:|---:|
| Vídeo | R$ 12 | R$ 400 |
| Retorno | R$ 30 | R$ 150 |

No exemplo, Vídeo capta o contato mais barato. Retorno exige menos verba por venda. Antes de aumentar o orçamento, ainda seria necessário comparar as margens e a capacidade de cada canal de absorver mais investimento.

A consulta roda no SQLite ou PostgreSQL sem conexão com plataformas de anúncios.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **06 · Campanhas e vendas**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
