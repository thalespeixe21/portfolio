[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 07

# Distribuição de leads

**Como entregar um novo contato ao comercial assim que ele chega?**

Make · Webhooks · CRM

Um pedido de contato podia ficar parado até a próxima atualização manual da planilha.

## Resultado na operação

O comercial passou a receber os novos contatos sem depender da atualização manual da planilha. O registro de entrega indica a chegada à equipe, sem pressupor que o vendedor já respondeu.

## Como executei

Usei webhooks para receber o evento de cadastro e o Make para encaminhar as informações ao time comercial. Assim, o fluxo podia começar no envio do formulário.

[Simulação local do fluxo](exemplo.py) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Etapas da entrega do formulário e fila comercial](../../demo/imagens/07.png)

Simule a entrada de um contato. A mudança de estado representa o fluxo e não envia mensagens nem chama sistemas externos.

## Como funciona o fluxo

| Etapa | O que acontece | O que conferir |
|---|---|---|
| Cadastro | O formulário recebe o pedido de contato. | A origem e o interesse estão identificados? |
| Integração | O webhook inicia o cenário no Make. | Os campos chegam no formato que o comercial usa? |
| Entrega | O registro fica disponível ao time. | O contato chegou à fila? |

Na demonstração, o cadastro L-024 entra na fila e a resposta continua aguardando atendimento. Isso mostra a diferença entre o tempo de entrega do sistema e o tempo de resposta da equipe.

### Teste sem integrações

Execute `python exemplo.py` nesta pasta. A [simulação em Python](exemplo.py) usa o mesmo evento duas vezes para ilustrar como evitar duplicidade. A implementação profissional utilizou Make e webhooks. A amostra local não dispara comunicações.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **07 · Distribuição de leads**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
