[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 09

# Modelos de BI

**Como entregar novos painéis sem reconstruir a mesma base de análise?**

Power BI · Power Query · DAX · PostgreSQL

Em consultoria, os projetos pediam indicadores parecidos, mas cada cliente trazia os dados em um formato diferente.

## Resultado na operação

A padronização reduziu em cerca de 40% o tempo de entrega de dashboards personalizados. A equipe pôde dedicar mais tempo à validação dos indicadores de cada projeto.

## Como executei

Organizei os dados em um modelo estrela, com tabelas de fatos e dimensões. Padronizei os tratamentos no Power Query, as medidas em DAX e a estrutura visual em modelos reutilizáveis do Power BI.

[Medidas demonstrativas em DAX](medidas.dax) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Relacionamentos, filtros por produto e medidas de vendas](../../demo/imagens/09.png)

Alterne o produto e observe como o mesmo conjunto de medidas responde ao filtro. A visualização é uma reconstrução web da lógica, sem arquivos de clientes.

## O que fica no modelo

| Camada | Parte que pode ser reaproveitada | Parte que precisa de validação |
|---|---|---|
| Power Query | Tipos, nomes de colunas e preparação da base | Campos e formatos de origem |
| Modelo | Relações entre vendas e dimensões | Chaves, datas e nível de detalhe |
| DAX | Medidas comuns de venda e ticket médio | Regras de cancelamento e devolução |
| Relatório | Hierarquia visual e filtros | Pergunta que o painel deve responder |

### Reproduza no Power BI

1. Importe [vendas.csv](vendas.csv), dê à tabela o nome `Vendas` e configure `valor` como número. O arquivo contém um pedido fictício por linha.
2. Crie as [medidas em DAX](medidas.dax) separadamente e adicione um filtro por produto. Se necessário, ajuste o separador de argumentos para a configuração regional.
3. Confira os cartões. Sem filtro, são 42 pedidos e R$ 6.840. Para Essencial, são 24 pedidos e R$ 2.880.

O exemplo reduz o modelo a uma tabela para facilitar a conferência das medidas. A tela web demonstra a lógica dos filtros e não reproduz um arquivo de cliente.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **09 · Modelos de BI**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
