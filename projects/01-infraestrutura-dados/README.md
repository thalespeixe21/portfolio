[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 01

# Integração de dados

**Como manter relatórios atualizados sem baixar arquivos de cada plataforma?**

Python · PostgreSQL · GitHub Actions

Os dados de vendas, reembolsos e campanhas ficavam em sistemas diferentes. A cada atualização, era preciso reunir os arquivos e conferir se os registros já tinham sido importados.

## Resultado na operação

As áreas passaram a consultar uma base comum sem esperar a exportação manual de cada plataforma. As conferências puderam se concentrar nas divergências.

## Como executei

Conectei APIs e planilhas a uma rotina em Python. Defini regras de identificação por fonte, tratei registros repetidos e organizei a carga no PostgreSQL. Agendei a execução pelo GitHub Actions e usei consultas SQL para consolidar os indicadores.

[Extração e carga em Python](sample-code/sync_engine.py) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Controle do lote importado com duplicidade e pedido sem código](../../demo/imagens/01.png)

Reprocesse o lote. Os pedidos que já entraram continuam na base uma única vez. O registro sem código fica separado para revisão.

## Por que a chave muda conforme a fonte

Um pedido pode aparecer de novo numa atualização. Já um reembolso pode ocorrer mais de uma vez para a mesma compra. Eliminar todas as linhas repetidas pelo código do pedido apagaria devoluções legítimas.

Na [rotina de carga](sample-code/sync_engine.py), cada tipo de dado tem sua própria regra. Para campanhas, a consolidação usa dia e campanha. Para reembolsos, também entram o tipo de evento, a data e o valor. Essa combinação aponta possíveis duplicidades e merece conferência quando eventos legítimos forem idênticos.

### Teste no exemplo

Clique em **Reprocessar lote**. O lote fictício tem seis linhas, uma repetida e outra sem código. A primeira carga inclui quatro pedidos. O reprocessamento mantém os quatro e insere zero pedidos novos.

O [exemplo de agendamento](sample-code/github_actions_workflow.yml) mostra como disparar o processo. Ele é uma amostra de configuração e não executa cargas neste repositório.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **01 · Integração de dados**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
