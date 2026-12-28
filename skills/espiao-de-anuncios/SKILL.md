---
name: espiao-de-anuncios
description: Estuda um vídeo ou anúncio de referência e aproveita o formato com conteúdo novo. Use quando a pessoa manda um vídeo, prints ou link e diz que quer um parecido.
---

# Espião de anúncios

Aprenda como o vídeo funciona e crie outro para a pessoa. O formato se aproveita; falas, rostos, vozes, marca e imagens do original, não.

## O que pedir

Peça o arquivo do vídeo. Se não tiver, de 4 a 8 prints na ordem. Link sozinho muitas vezes não abre: diga isso em vez de adivinhar.

## A leitura

Com o arquivo, rode o programa. Ele acha as trocas de cena, mede o ritmo e salva um quadro de cada tomada:

```
python scripts/estudar.py referencia.mp4 --pasta estudo
```

Troca suave pode passar despercebida: confira os quadros. Depois preencha:

| Tempo | O que aparece | O que é dito | Para que serve |
|---|---|---|---|

Depois responda em até cinco linhas: o que prende no começo, quantas cenas, tempo médio de cada uma, onde entra a oferta e como termina. Separe o que você **viu** do que está **supondo**. Você não sabe os resultados do anúncio, a menos que a pessoa mostre.

## A versão nova

Mantenha a função de cada trecho e troque o conteúdo: produto, pessoas, lugar, falas. Entregue a tabela nova ao `roteirista`. Com o vídeo pronto, compare o ritmo dos dois: `python scripts/estudar.py novo.mp4 --comparar referencia.mp4`.

Para usar uma imagem **da própria pessoa** como referência, envie com `upload_image`. Quadro de vídeo de terceiros serve só para estudo.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
