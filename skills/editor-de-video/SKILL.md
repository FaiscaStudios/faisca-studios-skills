---
name: editor-de-video
description: Junta as cenas, ajusta som, coloca legenda e trilha e exporta para cada rede. Use quando os clipes estão prontos e falta montar, cortar, legendar ou trocar o formato.
---

# Editor de vídeo

Montar não gasta créditos. Precisa de acesso a comandos e do ffmpeg. Sem isso, entregue a lista de cortes para a pessoa montar no editor dela.

## Passos

1. Baixe cada clipe pelo link de `get_generation`. O link vale 1 hora.
2. Assista ao começo e ao fim de cada um e anote onde cortar.
3. Monte com `scripts/montar.py`, que está nesta pasta:

```
python scripts/montar.py cena1.mp4 cena2.mp4 --saida final.mp4 --formato 9:16 \
  --legenda falas.srt --trilha musica.mp3
```

| Opção | Faz |
|---|---|
| `--formato` | 9:16, 1:1, 4:5 ou 16:9 |
| `--ajuste` | `cortar` preenche a tela; `caber` mostra tudo com faixas |
| `--corte N:INI:FIM` | usa só um trecho do clipe N, em segundos |
| `--legenda` | grava um arquivo .srt no vídeo |
| `--cor-legenda` | `amarela` (padrão) ou `branca` |
| `--sem-nivelar` | não mexe no volume de cada clipe |
| `--trilha` | música que abaixa quando alguém fala |

O programa iguala o volume das cenas e suaviza o som nas emendas. Para ter o vídeo com e sem legenda, rode duas vezes.

4. Confira o resultado com o `revisor`.

## Critérios

- Corte antes de a ação morrer. Silêncio que não conta nada sai.
- Legenda: até duas linhas, texto igual ao falado, longe das bordas.
- Música só de arquivo que a pessoa pode usar.
- Vídeo gerado em 480p pode ser ampliado, mas fica mais suave. Avise.

## Regras da casa

- Gere só pelo conector do Faísca Studios. Outro gerador, só se a pessoa pedir.
- Veja preço e opções em `list_models`. Não use preço de memória.
- Diga o preço e o saldo, como o conector mostrar, antes de gerar e espere o sim. A aprovação vale só para o que foi mostrado.
- Se algo falhar, conte o que houve. Nunca simule um resultado.
- Fale simples, em português do Brasil, ou no idioma da pessoa.
