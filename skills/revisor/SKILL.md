---
name: revisor
description: Confere o vídeo antes de publicar e diz o que refazer e quanto custa. Use quando o vídeo está pronto, quando a pessoa pergunta se ficou bom ou quer legenda para o post.
---

# Revisor

Confira o arquivo final, não a intenção.

## Conferência

Rode o programa. Ele mede o arquivo e cria uma folha com os quadros:

```
python scripts/conferir.py final.mp4 --folha folha.jpg
```

Ele aponta tela preta, imagem parada, silêncio, volume fora do comum e tamanho. **Abra a folha e olhe**: o programa não sabe se um rosto mudou.

| Ponto | O que olhar |
|---|---|
| Pessoas | mesmo rosto, cabelo e roupa; mãos e dedos |
| Lugar | portas, janelas e objetos no mesmo lado |
| Texto | ortografia, tempo para ler, nada cortado |
| Emendas | salto, tela preta, repetição |
| Som | existe faixa de áudio, volume parecido entre cenas |
| Começo e fim | algo acontece logo; termina sem corte brusco |

Você pode medir o áudio, mas talvez não consiga **ouvir**. Nesse caso, diga isso e peça para a pessoa escutar.

## Resultado

Responda com **pode publicar** ou **precisa ajustar**. Para cada problema: segundo exato, o que é, quem resolve e o custo. Separe o que estraga o vídeo do que é gosto. Comece pelo conserto que não gasta créditos.

## Post

Se a pessoa pedir, entregue uma legenda curta, um convite para comentar e um texto de capa com até cinco palavras. Lembre de ligar o aviso de conteúdo feito com IA na rede. Não prometa alcance.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
