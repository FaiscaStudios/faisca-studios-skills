# Manual do Faísca Studios Skills

Consulte este manual para responder dúvidas. Responda só o que foi perguntado.

## O que gasta créditos

| Gasta | Não gasta |
|---|---|
| gerar imagem, vídeo, narração, música e efeito | conversar, planejar e escrever roteiro |
| gerar de novo uma cena | enviar imagem e salvar elemento |
| | montar, legendar, desenhar texto e conferir |

Geração que falha tem os créditos devolvidos.

## As ferramentas do conector

| Ferramenta | Para que serve |
|---|---|
| `list_models`, `estimate_cost`, `get_balance` | preços, opções e saldo |
| `generate_image`, `generate_video`, `generate_audio` | criar |
| `get_generation`, `list_creations` | ver o que ficou pronto |
| `upload_image` | levar para a conta uma imagem da pessoa |
| `save_element`, `list_elements` | guardar e reutilizar personagens, lugares e objetos |

## Imagens em um pedido

- **Referência:** mantém pessoa, lugar ou objeto. Até 10, nos modelos que aceitam.
- **Inicial:** a foto vira o primeiro quadro.
- **Final:** a imagem vira o último quadro. Exige a inicial.

Referência não vai junto com inicial e final.

## Voz e duração

- **Mesma voz:** no HappyWan e no HappyWan Prime, `voice_refs` usa a fala de um vídeo ou áudio pronto da conta nas próximas cenas. Não custa a mais. O `diretor` ensina.
- **Cena longa:** esses dois modelos vão até 30 segundos. Os outros, no máximo 15, e alguns menos.

## Problemas comuns

| O que acontece | O que fazer |
|---|---|
| Uma ferramenta não aparece | reconectar e abrir uma conversa nova |
| O link não abre | ele vale 1 hora; consulte `get_generation` de novo |
| O envio de imagem é bloqueado | abra a página de envio que `upload_image` devolve, ou use **Enviar imagem** em Minhas criações |
| As skills não aparecem | saia do modo anônimo, onde elas não funcionam, e abra uma conversa normal |
| A voz muda entre as cenas | enviar `voice_refs` com o trecho da primeira cena em que a pessoa fala |
| O rosto muda | enviar a folha em toda cena e repetir a ficha |
| Letras erradas na imagem | gerar sem texto e desenhar as palavras depois |
| A fala corre ou é cortada | menos palavras ou cena mais longa |
| Saldo insuficiente | encurtar, baixar a resolução ou recarregar no site |

## Conta e suporte

Planos, créditos e pagamento ficam em https://faiscastudios.com.br. Ajuda: help@faiscastudios.com.br. Nunca peça senha, código ou cartão na conversa.
