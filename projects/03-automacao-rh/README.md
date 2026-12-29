[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 03

# Operações de RH

**Como atualizar os cadastros sem perder informações já validadas?**

Python · Google Sheets · PostgreSQL

A planilha de origem e o cadastro da equipe tinham campos diferentes. A atualização precisava preservar os dados complementares já registrados.

## Resultado na operação

O RH passou a ter uma visão consolidada do quadro de pessoas. A rotina preservava os campos complementares sem exigir que alguém os digitasse novamente.

## Como executei

Mapeei os campos da planilha, padronizei departamentos e separei os dados mantidos no banco dos que vinham da fonte. Automatizei a sincronização e preparei consultas por departamento e situação cadastral.

[Rotina em Python](sample-code/hr_sync.py) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Cadastros e situação dos campos preservados na sincronização](../../demo/imagens/03.png)

Alterne entre a origem e a base consolidada. Os exemplos usam identificadores fictícios, sem nomes ou contatos.

## Decisão técnica

Separei a responsabilidade por cada campo. As informações da equipe vêm da planilha. Os dados complementares mantidos no banco precisam sobreviver à sincronização. A [amostra do tratamento em Python](sample-code/hr_sync.py) ilustra a leitura e a preservação desses campos.

### Confira no exemplo

Na opção **Planilha de origem**, o campo complementar fica vazio. Em **Base consolidada**, os cadastros fictícios já conhecidos preservam esse campo e o novo registro E-12 fica pendente para revisão. A distribuição considera apenas pessoas ativas.

O exemplo não usa cadastros reais nem executa rotinas de admissão ou desligamento.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **03 · Operações de RH**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
