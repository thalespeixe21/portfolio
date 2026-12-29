[← Portfólio de Thales Peixe](../../README.md) &nbsp; / &nbsp; Projeto 02

# Dashboard financeiro

**Quanto a campanha precisa vender para cobrir os custos?**

PostgreSQL · Supabase · JavaScript · Netlify

A direção precisava comparar receita e custos, entender a contribuição das assinaturas e avaliar o investimento em mídia. Dependia de um relatório que rodava em uma máquina específica.

## Resultado na operação

A direção passou a consultar o resultado do mês pelo navegador e a testar o investimento necessário para cobrir os custos antes de decidir sobre a verba de campanha.

## Como executei

Organizei no PostgreSQL a apuração mensal do resultado. Separei vendas avulsas de assinaturas e criei uma aplicação web com acesso autenticado pelo Supabase. As consultas SQL alimentavam a visão mensal, a composição dos custos e um simulador de cenários.

[Lógica do simulador original](sample-code/scenario_simulator.js) · [Baixar demonstração (.zip)](https://github.com/thalespeixe21/portfolio/raw/refs/heads/master/demo/portfolio-interativo.zip)

## Demonstração com dados fictícios

![Receita líquida e custos mensais com análise da composição de despesas](../../demo/imagens/02.png)

Alterne a janela do gráfico e abra o simulador. Aumente a taxa de reembolso e observe o retorno mínimo necessário para cobrir os custos.

## Como o resultado é calculado

1. **Consulta no banco.** A [função SQL de referência](sample-code/dashboard_rpc.sql) reúne os indicadores por período. Na aplicação web, o acesso era autenticado.
2. **Leitura do mês.** A visão separa vendas depois dos reembolsos, assinaturas líquidas e custos. O gráfico compara meses e os cartões mostram o mês de referência.
3. **Decisão sobre mídia.** O [simulador](sample-code/scenario_simulator.js) permite testar premissas antes de ajustar o orçamento. A demonstração pública implementa uma versão simplificada com dados locais.

## Simulação de sensibilidade

![Simulador com taxa de reembolso de 12% e dados fictícios](../../demo/imagens/02-simulador.png)

No cenário fictício, a campanha movimenta R$ 120 mil em vendas brutas com R$ 40 mil de investimento em mídia. As assinaturas líquidas somam R$ 18 mil e os demais custos, R$ 56 mil.

| Indicador do exemplo | Referência | Mais reembolsos |
|---|---:|---:|
| Taxa de reembolso | 5% | 12% |
| Receita após reembolsos e assinaturas | R$ 132.000 | R$ 123.600 |
| Resultado após custos | R$ 36.000 | R$ 27.600 |
| Margem sobre a receita líquida | 27,3% | 22,3% |
| ROAS de equilíbrio | 2,05x | 2,22x |

O ROAS mede as vendas brutas da campanha divididas pelo investimento em mídia. Aqui, mantê-lo em 3,00x enquanto os reembolsos aumentam reduz o resultado em R$ 8.400. Por isso as duas premissas aparecem juntas.

```text
vendas brutas = mídia × ROAS
receita líquida = vendas brutas × (1 − taxa de reembolso) + assinaturas líquidas
resultado = receita líquida − mídia − demais custos
ROAS de equilíbrio = (mídia + demais custos − assinaturas líquidas)
                      ÷ (mídia × (1 − taxa de reembolso))
```

A projeção mantém as assinaturas constantes, considera apenas os custos exibidos e não substitui uma demonstração contábil completa.

---

Para testar, extraia o ZIP, abra `index.html` no navegador e selecione **02 · Dashboard financeiro**. As [instruções da demonstração](../../demo/README.md) explicam como reproduzir as capturas.
