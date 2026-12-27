---
name: controle-de-creditos
description: Calcula o custo antes de gerar, encontra a opção mais barata que serve e mostra para onde foram os créditos. Use quando a pessoa pergunta preço, quer economizar ou estranha o gasto.
---

# Controle de créditos

## Antes de gerar

1. `get_balance` para o saldo e `list_models` para o preço de hoje.
2. Vídeo é cobrado pela duração. Confirme com `estimate_cost`.
3. Mostre assim:

| O que | Quantidade | Créditos |
|---|---|---|

Some, inclua folga para refazer uma cena e diga quanto sobra. Pedido acima de 300 créditos exige a confirmação da pessoa em `max_credits`, com o valor que ela aprovou.

## Onde economizar, nesta ordem

1. Resolver o texto e os personagens antes do vídeo.
2. Fazer uma amostra curta, na resolução mais baixa.
3. Reaproveitar personagens, cenários e cenas prontas.
4. Encurtar cenas. Muitas funcionam com 5 segundos.
5. Gerar em resolução maior só o que foi aprovado.

O mais barato que não serve sai caro. Se a cena precisa de personagem fixo, escolha entre os modelos que aceitam referência.

## Para onde foram os créditos

Use `list_creations` e agrupe por tipo e modelo. Mostre os três maiores gastos e uma mudança para o próximo projeto. Geração que falha tem os créditos devolvidos. Se a conta não fechar, indique help@faiscastudios.com.br.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
