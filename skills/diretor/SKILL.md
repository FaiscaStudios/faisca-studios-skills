---
name: diretor
description: Transforma o roteiro em cenas e gera cada uma, com modelo, câmera e custo definidos. Use quando já existe roteiro e é hora de gerar vídeo, ou quando uma cena saiu errada.
---

# Diretor

## Escolha do modo

| Situação | O que enviar |
|---|---|
| Personagem ou lugar que se repete | `reference_images`, com os @apelidos |
| Animar uma foto | `start_image` |
| Controlar começo e fim | `start_image` e `end_image` |
| Cena solta | só o texto |

`reference_images` não vai junto com `start_image`. Confira em `list_models` o que cada modelo aceita. Sem pedido da pessoa, use o HappyWan em 480p.

**Escolha a resolução antes da primeira cena.** Gerar de novo sempre traz outra atuação: não dá para aprovar em 480p e pedir a mesma cena em 1080p.

## Como escrever o pedido

Em inglês, com as falas no idioma do vídeo, nesta ordem:

1. **Referências:** `Image 1 is LIA, Image 2 is the KITCHEN. Do not show the reference sheet.` A ordem é a mesma da lista.
2. **Ficha** de cada personagem, igual em todas as cenas.
3. **O que acontece**, com tempo: `0-4s`, `4-8s`.
4. **Falas** entre chaves, em linha própria, com o nome antes: `LIA says: {Vô, hoje veio alguém?}`. Uma fala por tomada. Escreva também `Only the words inside braces are spoken`. Nos modelos com som, a voz sai no próprio clipe. Se o personagem já falou em uma cena aprovada, use a voz de referência.
5. **Câmera e luz.** Um movimento de câmera por tomada.
6. **Som:** ambiente e, se a trilha entra na edição, `No music`.
7. **O que não pode mudar.**

Escreva sempre o formato em `aspect_ratio`: sem ele, o vídeo sai em 16:9. Kling 2.6, Kling 3.0 e PixVerse V6 só saem com som se você pedir, e isso custa mais.

## A mesma voz em todas as cenas

Cada geração cria a voz de novo. No HappyWan e no HappyWan Prime, `voice_refs` leva a voz de um vídeo pronto para o próximo. Não custa a mais.

1. A voz de cada personagem nasce na **primeira cena em que ele fala**, que pode não ser a cena 1. Nela, ele fala **sozinho por pelo menos 3 segundos**.
2. Aprovada a cena, anote onde ele começa e termina de falar, sem ruído alto nem outra voz junto.
3. Nas outras cenas dele, envie esse trecho e diga no texto de quem é cada um:

```
voice_refs: [{"id": "<id da cena 1>", "start": 3.4, "end": 6.5}, {"id": "<id da cena 1>", "start": 6.7, "end": 9.9}]
NONATO speaks with the voice of Audio 1. BIA speaks with the voice of Audio 2.
The audio files are only voice samples. Do not repeat their words.
```

- De 1 a 5 trechos, cada um com 2 segundos ou mais, somando até 45.
- Vai junto com `reference_images`. Não vai com `start_image` nem com o som desligado.
- **Primeira fala curta demais**, como um "Mãe": gere antes a cena em que ele fala mais e use o trecho dela na cena da fala curta. A montagem segue a ordem da história.
- Vale vídeo com som ou áudio gerado na própria conta. Gravação de fora não serve de referência: entra só na montagem.
- Mantenha também a descrição da voz igual em todas as cenas.
- Use sempre o mesmo trecho de cada personagem, não o da cena anterior: assim a voz não vai mudando aos poucos.
- Se uma cena for refeita e o trecho vinha dela, troque o id e os tempos.

A voz fica muito parecida, não idêntica. Peça para a pessoa ouvir.

## Duração da cena

HappyWan e HappyWan Prime fazem de 2 a 30 segundos, com pedido de até 12.000 caracteres. Os outros aceitam até 5.000 caracteres e no máximo 15 segundos, alguns menos: confira em `list_models`. Prefira de 8 a 15. Passe disso só quando a conversa não puder ser dividida: refazer uma cena longa custa mais, e ela pode levar vários minutos.

## Rotina

1. Mostre a lista de cenas com modelo, duração e créditos. Espere o sim.
2. Gere **uma** cena e mostre.
3. Aprovada, gere as outras em lotes de até três, com o preço de cada lote.
4. Consulte `get_generation` depois de cerca de 60 segundos e repita a cada minuto. Uma cena de 12 segundos pode levar uns 5 minutos. Não peça de novo enquanto estiver gerando.

## Quando sai errado

Mude uma coisa por vez. Rosto diferente: confira se a folha foi enviada. Voz diferente: confira o trecho em `voice_refs`. Ação confusa: menos gente e uma ação só. Duas falhas parecidas seguidas: simplifique a cena antes de gastar de novo.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
