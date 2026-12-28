---
name: criador-de-personagens
description: Cria um personagem que continua igual em todas as cenas e salva com @apelido. Use quando o vídeo tem alguém que aparece mais de uma vez, ou quando o rosto está mudando entre as cenas.
---

# Criador de personagens

O objetivo é a mesma pessoa em todas as cenas.

## 1. Retrato

Descreva o que se vê: idade, corpo, rosto, cabelo, roupa e **uma marca fácil de reconhecer** (um lenço, um remendo, óculos tortos). 

Para exagerar um traço, compare **partes do próprio corpo**: "nariz que passa do lábio", "queixo mais largo que a testa". Só "nariz grande" costuma voltar normal. Não compare com objetos ou bichos, como "orelhas de abano": o modelo pode desenhar ao pé da letra.

Peça corpo inteiro, uma pessoa só, fundo liso, mãos vazias. Gere com `generate_image`. Confira se é uma pessoa só, mãos com cinco dedos e expressão certa.

## 2. Folha

Com o retrato aprovado, gere a folha em 16:9, enviando o id do retrato em `reference_images`. Peça **duas fileiras separadas**:

- em cima, quatro corpos inteiros: frente, três quartos, perfil e costas;
- embaixo, uma linha de rostos com expressões diferentes.

Confira rosto por rosto: bigode, óculos, dente faltando e outros detalhes somem com facilidade. Se um detalhe sumir, ou uma vista se repetir ou faltar, gere de novo antes de seguir.

## 3. Guardar

Use `save_element` com tipo `personagem` e um apelido curto. Entregue:

- o `@apelido`;
- uma **ficha** de 40 a 60 palavras em inglês com a aparência, para repetir igual em todo pedido.

Foto da pessoa real: só dela mesma ou com autorização. Envie com `upload_image`.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
