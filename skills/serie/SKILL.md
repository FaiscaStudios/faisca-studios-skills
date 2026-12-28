---
name: serie
description: Transforma um vídeo aprovado em uma série com o mesmo personagem, estrutura e final, gastando menos por episódio. Use quando a pessoa quer postar toda semana ou repetir um vídeo que funcionou.
---

# Série

O primeiro episódio é o molde. Só comece os outros depois de ele estar aprovado.

## Ficha da série

Preencha `assets/ficha-da-serie.md` e guarde com o projeto. Ela responde: o que é sempre igual, o que muda, quem são os personagens e como termina.

## O que se reaproveita

| Parte | Por episódio |
|---|---|
| Personagens e lugares | mesmos @apelidos |
| Vozes | mesmos trechos em `voice_refs`, tirados da primeira cena em que cada um fala |
| Abertura e encerramento | mesmos clipes, sem gerar de novo |
| Estrutura e tempos | iguais |
| Problema, falas e virada | novos |

Conte quantas cenas são novas de verdade e mostre o custo por episódio, separado do custo do primeiro.

## Planejar

1. Liste dez temas em uma linha cada. A pessoa escolhe quatro.
2. Escreva os quatro roteiros antes de gerar qualquer cena.
3. Agrupe as cenas pelo lugar. Gere uma de cada episódio e confira.
4. Monte com as mesmas opções de `montar.py`.

Cada episódio funciona para quem nunca viu os outros. Depois de quatro publicados, use `leitor-de-resultados` antes de fazer mais.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
