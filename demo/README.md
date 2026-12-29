# Demonstrações interativas

[← Voltar ao portfólio](../README.md)

[Baixe a demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip), extraia o ZIP e abra `index.html` no navegador. Se já clonou o repositório, abra [index.html](index.html) diretamente. Escolha o projeto pelo menu lateral ou pelo seletor no celular.

O HTML contém os dados fictícios e toda a lógica de exibição. Funciona offline, sem autenticação, chamadas de rede ou gravação de dados. As telas foram reconstruídas para demonstrar decisões dos projetos. As integrações de produção e os arquivos de clientes ficam fora do repositório.

| Tela | O que testar |
|---|---|
| 01 | Reprocessar um lote e conferir que a contagem de pedidos permanece igual. |
| 02 | Abrir o simulador e elevar os reembolsos de 5% para 12%. O resultado passa de R$ 36.000 para R$ 27.600. |
| 03 | Alternar a planilha de origem e a base consolidada. |
| 04 | Filtrar pendências e selecionar o código de um pedido. |
| 05 | Trocar o ranking de volume pela taxa por bairro. |
| 06 | Comparar a ordenação por custo de captação e por custo de mídia por venda. |
| 07 | Simular um envio local e verificar o estado da fila comercial. |
| 08 | Selecionar uma pergunta e conferir o cálculo nas linhas exibidas. |
| 09 | Filtrar um produto e conferir o ticket médio. |

## Reproduzir os prints

O script é opcional. Com Python e uma instalação do Chromium do Playwright, execute os comandos na raiz do portfólio.

```sh
python -m pip install playwright
python -m playwright install chromium
python demo/capturar.py
```

O script abre o HTML local em um contexto temporário sem acesso à rede e grava dez arquivos PNG em [imagens](imagens/). Também gera `portfolio-interativo.zip` com o HTML para download. O segundo print financeiro mostra a mudança na taxa de reembolso. Os números nos prints são exclusivamente ilustrativos.

## Código de referência

As amostras nas pastas dos projetos explicam partes de cada solução. As rotinas de integração originais exigem adaptação a um ambiente de dados. Para explorar os casos, basta usar o HTML offline.
