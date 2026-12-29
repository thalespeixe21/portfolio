[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 05

# Retenção por bairro

**Onde a equipe técnica deve investigar as causas dos cancelamentos?**

Power BI · Excel · Análise de retenção

O volume total de cancelamentos escondia diferenças entre bairros. A equipe precisava separar problemas de conexão de outros motivos de saída.

## Resultado na operação

Suporte e equipe técnica usaram a análise para priorizar substituições de equipamentos e melhorias na rede. No período das ações de retenção, a taxa passou de 60% para 80% e os cancelamentos caíram 30%. O painel apoiou as decisões junto com outras iniciativas da equipe.

## Como executei

Cruzei os motivos de cancelamento e as reclamações por bairro. Montei no Power BI uma visão de retenção que permitia investigar a concentração das perdas e os motivos registrados.

[Consulta demonstrativa por bairro](exemplo.sql) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Taxa de cancelamento e reclamações de conexão por bairro](../../demo/imagens/05.png)

Alterne entre quantidade e taxa por base de clientes. Um bairro com mais cancelamentos pode ter uma proporção menor de perdas. A taxa exibida aqui é de cancelamento, não de retenção.

## Por que usei mais de uma medida

Um bairro com uma base grande pode concentrar o maior número de perdas mesmo quando a taxa de cancelamento é relativamente baixa. Para escolher onde investigar, é importante conhecer o tamanho da base e verificar os motivos registrados pelo suporte.

### Reproduza a comparação

A [consulta SQL](exemplo.sql) usa uma linha por bairro com números fictícios. Cole a consulta no SQLite ou no PostgreSQL. A taxa considera as saídas sobre a base inicial do mês.

| Bairro fictício | Clientes no início | Saídas | Taxa | Saídas por motivo técnico |
|---|---:|---:|---:|---:|
| Colinas | 1.200 | 36 | 3,0% | 8 |
| Jardins | 450 | 27 | 6,0% | 20 |

Colinas lidera em volume. Jardins merece investigação pela taxa maior e pela concentração de motivos técnicos. Uma visita de campo ainda é necessária para confirmar a causa.

Os percentuais de retenção do projeto descrevem a experiência profissional. A base fictícia acima ilustra o raciocínio e não reproduz aqueles resultados.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **05 · Retenção por bairro**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
