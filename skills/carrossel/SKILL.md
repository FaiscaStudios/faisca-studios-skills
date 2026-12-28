---
name: carrossel
description: Cria post de várias telas para deslizar, com história, textos e artes prontas. Use quando a pessoa pede carrossel, sequência de imagens, lista ou post explicativo.
---

# Carrossel

De 5 a 8 telas. Cada uma dá um motivo para ver a próxima.

## A sequência

| Tela | Função | Palavras |
|---|---|---|
| 1 | promessa ou pergunta, grande | até 8 |
| 2 | por que importa para quem lê | até 25 |
| do meio | uma ideia por tela | até 30 |
| penúltima | o resumo que vale salvar | até 30 |
| última | um pedido só | até 15 |

Escreva tudo e aprove o texto antes de fazer imagem.

## As artes

O texto **não** é gerado pela IA. O programa desenha as palavras, sem erro de letra e sem gastar créditos:

```
python scripts/fazer_arte.py artes.json --pasta saida
```

Veja o modelo em `assets/exemplo.json`. O programa avisa quando o texto não cabe: corte palavras, não diminua a letra.

Fundo pode ser cor, foto da pessoa ou imagem gerada. Duas ou três imagens geradas bastam. Peça a área do texto vazia e sem letras. Os modelos não geram em 4:5: peça em 3:4, e o programa ajusta.

## Conferir

Abra todas as artes. Leia no tamanho de um celular. Veja se a primeira faz sentido sozinha e se as cores são as mesmas em todas. Dados e números precisam de fonte. Entregue as imagens na ordem e a legenda do post.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
