---
name: video-de-empresa
description: Receita pronta de anúncio curto para um negócio, com fotos e oferta reais. Use quando a pessoa tem loja, serviço ou produto e quer um vídeo para divulgar.
---

# Vídeo de empresa

De 15 a 30 segundos, vertical, com uma mensagem só.

## Peça

- o que vende e para quem;
- a oferta e o prazo, se houver;
- como a pessoa compra: WhatsApp, endereço ou site;
- de 1 a 5 fotos reais, enviadas com `upload_image`.

## Modelo de 20 segundos

| Tempo | Função |
|---|---|
| 0-3 | o problema ou o resultado, em imagem |
| 3-10 | o produto resolvendo |
| 10-16 | um motivo concreto para confiar |
| 16-20 | oferta e como comprar |

Foto do produto entra como `start_image`, para ele aparecer como é. Essa cena não aceita `reference_images` nem `voice_refs`: se alguém fala no anúncio, faça a fala em outra cena. Preço, telefone e logo entram na edição, nunca gerados na imagem.

Não invente cliente, nota, prêmio ou desconto. Pessoa gerada por IA não pode dar depoimento como se fosse cliente real.

Siga com `roteirista`, `diretor`, `editor-de-video` e `revisor`.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
