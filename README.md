# Thales Peixe | Dados, BI e automação

Trabalho com dados desde a coleta até a decisão que alguém precisa tomar. Aqui mostro como usei Python, SQL e Power BI para conferir pagamentos, acompanhar vendas e priorizar melhorias na operação.

**[Dashboard financeiro](projects/02-dashboard-financeiro/)** · [Conciliação de pagamentos](projects/04-reconciliacao-pagamentos/) · [Retenção por bairro](projects/05-retencao-telecom/) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Quanto uma campanha precisa vender para cobrir os custos?

Construí um dashboard para a direção acompanhar o resultado do mês e simular mudanças na verba de mídia. Separar vendas avulsas e assinaturas ajudou a entender quanto cada uma contribuía para pagar os custos.

[![Dashboard financeiro com receita, custos e composição de despesas. Demonstração com dados fictícios.](demo/imagens/02.png)](projects/02-dashboard-financeiro/)

[Ver a execução, o simulador e as fórmulas](projects/02-dashboard-financeiro/) · [Consultar a amostra SQL](projects/02-dashboard-financeiro/sample-code/dashboard_rpc.sql)

> As imagens mostram reconstruções interativas com dados fictícios. Os resultados profissionais estão descritos em cada projeto, separados dos números usados nas demonstrações.

## Projetos

| Projeto | O que mudou na operação | Ferramentas |
|---|---|---|
| [01 · Integração de dados](projects/01-infraestrutura-dados/) | A coleta agendada substituiu a exportação manual de várias fontes. | Python, PostgreSQL, GitHub Actions |
| [02 · Dashboard financeiro](projects/02-dashboard-financeiro/) | A direção passou a consultar o resultado e testar cenários no navegador. | SQL, Supabase, JavaScript |
| [03 · Operações de RH](projects/03-automacao-rh/) | O time passou a consultar cadastros consolidados por área. | Python, Google Sheets |
| [04 · Conciliação de pagamentos](projects/04-reconciliacao-pagamentos/) | O financeiro conseguiu investigar repasses a partir de pedidos específicos. | Python, pandas, SQL |
| [05 · Retenção por bairro](projects/05-retencao-telecom/) | A análise orientou intervenções de rede. No período das ações, a retenção passou de 60% para 80%. | Power BI, Excel |
| [06 · Campanhas e vendas](projects/06-marketing-vendas/) | Marketing e vendas passaram a comparar custo de captação e conversão no CRM. | GA4, Power BI, CRM |
| [07 · Distribuição de leads](projects/07-automacao-comercial/) | O comercial passou a receber novos contatos sem atualizar uma planilha. | Make, webhooks |
| [08 · Consultas com IA](projects/08-consultas-ia/) | A direção passou a consultar indicadores em linguagem natural. | MCP, PostgreSQL |
| [09 · Modelos de BI](projects/09-modelos-bi/) | A padronização reduziu em cerca de 40% o tempo de entrega de dashboards personalizados. | Power Query, DAX, Power BI |

## Duas decisões que os dados ajudaram a tomar

| Quais repasses investigar? | Onde priorizar a equipe técnica? |
|---|---|
| [![Conciliação por pedido](demo/imagens/04.png)](projects/04-reconciliacao-pagamentos/) | [![Cancelamentos por bairro](demo/imagens/05.png)](projects/05-retencao-telecom/) |
| [Entender a conferência pedido a pedido](projects/04-reconciliacao-pagamentos/) | [Comparar volume e taxa de cancelamento](projects/05-retencao-telecom/) |

## Experimentar no navegador

[Baixe a demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip), extraia o ZIP e abra o arquivo `index.html` no navegador. As nove demonstrações funcionam sem internet, instalação ou login. Em cada tela, abra **Como executei e o que mudou na operação** para consultar o contexto do projeto.

[Ver o código da demonstração](demo/index.html) · [Como gerar as capturas](demo/README.md)
