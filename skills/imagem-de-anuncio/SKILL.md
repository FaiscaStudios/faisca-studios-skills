---
name: imagem-de-anuncio
description: Cria uma imagem que vende, com produto, oferta e preço bem legíveis. Use para post, story, anúncio pago ou imagem para mandar no WhatsApp.
---

# Imagem de anúncio

Quem vê precisa entender em dois segundos: o que é, por que quer e o que faz agora.

## Peça

Foto do produto, nome, benefício principal, preço, prazo e contato. O que faltar fica de fora; não invente.

## Monte

1. **Produto real:** envie a foto com `upload_image` e gere o ambiente com ela em `reference_images`. Confira se forma, cor e rótulo continuam os mesmos.
2. **Espaço:** peça a parte de cima ou de baixo vazia, sem letras.
3. **Texto:** desenhe com `scripts/fazer_arte.py`. Título com até 6 palavras, uma linha de apoio e o preço em destaque.

Os modelos não geram em 4:5: peça a imagem em 3:4, e o programa ajusta.

| Uso | Formato |
|---|---|
| Feed | 4:5 |
| Story e status | 9:16 |
| Quadrado e catálogo | 1:1 |

## Duas versões para testar

Mude **uma** coisa entre elas: a imagem, o título ou a oferta. Com duas mudanças, não dá para saber o que funcionou.

"Antes e depois" só com fotos reais. "De/por" só se o preço antigo foi praticado. Para anúncio de saúde, crédito, emprego ou imóvel, lembre a pessoa de conferir as regras da rede.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
