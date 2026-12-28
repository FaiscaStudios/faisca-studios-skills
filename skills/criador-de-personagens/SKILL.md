---
name: criador-de-personagens
description: Cria um personagem que continua igual em todas as cenas e salva com @apelido. Use quando o vídeo tem alguém que aparece mais de uma vez, ou quando o rosto está mudando entre as cenas.
---

# Criador de personagens

O objetivo é a mesma pessoa em todas as cenas.

## 1. Retrato

Descreva o que se vê: idade, corpo, rosto, cabelo, roupa e **uma marca fácil de reconhecer** (um lenço, um remendo, óculos tortos). 

Para exagerar um traço, compare **partes do próprio corpo**: "nariz que passa do lábio", "queixo mais largo que a testa". Só "nariz grande" costuma voltar normal. Não compare com objetos ou bichos, como "orelhas de abano": o modelo pode desenhar ao pé da letra.

Peça corpo inteiro, uma pessoa só, fundo cinza liso, mãos vazias. Gere com `generate_image`, em 16:9: escreva o formato, porque o padrão é quadrado. Confira se é uma pessoa só, mãos com cinco dedos e expressão certa.

Se só um detalhe falhou, corrija a própria imagem: envie-a em `reference_images` e escreva `Edit Image 1`, o que muda e o que fica igual.

## 2. Folha

Com o retrato aprovado, gere a folha em 16:9, enviando o id do retrato em `reference_images`. Peça **duas fileiras separadas**:

- em cima, quatro corpos inteiros: frente, três quartos, perfil e costas;
- embaixo, oito rostos com expressões diferentes. Se saírem cortados ou repetidos, peça seis.

Confira rosto por rosto: bigode, óculos, dente faltando e outros detalhes somem com facilidade. Se um detalhe sumir, ou uma vista se repetir ou faltar, gere de novo antes de seguir.

## 3. Guardar

Use `save_element` com tipo `personagem` e um apelido curto. Entregue:

- o `@apelido`;
- uma **ficha** em inglês, de 300 a 450 caracteres, com a aparência. Escreva a partir da imagem aprovada e repita igual em todo pedido.

Foto da pessoa real: só dela mesma ou com autorização. Envie com `upload_image`.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
