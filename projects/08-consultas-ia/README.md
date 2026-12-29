[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 08

# Consultas com IA

**Como consultar os indicadores financeiros em linguagem natural?**

MCP · SQL · PostgreSQL

A direção precisava consultar vendas e reembolsos sem montar consultas SQL a cada dúvida.

## Resultado na operação

A direção passou a consultar indicadores e campanhas em linguagem natural. A definição de cada métrica continuou sendo necessária para interpretar a resposta.

## Como executei

Desenvolvi um servidor MCP para conectar agentes de IA aos dados financeiros. As consultas organizavam as informações por indicador e período para responder às perguntas da operação.

[Função demonstrativa de consulta](exemplo.py) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Cálculo de vendas e tabela para conferência](../../demo/imagens/08.png)

Escolha uma pergunta para ver o cálculo e a tabela de origem. A demonstração usa perguntas fixas e resultados determinísticos. Não executa um modelo de IA nem conecta o servidor de produção.

## O papel de cada componente

O servidor MCP faz a ponte entre o agente e as ferramentas de consulta. Para a mesma pergunta, é importante definir a medida antes de montar a resposta. Vendas brutas e vendas após reembolsos, por exemplo, pedem cálculos diferentes.

### Confira a resposta

A demonstração oferece três perguntas fixas. Cada opção exibe o total, a regra e os valores usados. No exemplo fictício, R$ 93 mil em vendas menos R$ 4 mil em reembolsos resultam em R$ 89 mil antes de taxas e custos.

Execute `python exemplo.py` para ver as devoluções da [função de consulta](exemplo.py). Ela aceita apenas os indicadores do exemplo. É uma representação da etapa de cálculo, sem credenciais, servidor MCP ou chamadas de IA.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **08 · Consultas com IA**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
