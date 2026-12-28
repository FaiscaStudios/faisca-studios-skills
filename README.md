<p align="center"><img src="assets/logo.svg" width="96" alt="Faísca Studios"></p>

# Faísca Studios Skills

Uma equipe de vídeo dentro do seu assistente. Você conta a ideia, e os especialistas cuidam do roteiro, dos personagens, das cenas e da montagem, sempre mostrando o preço antes de gastar créditos.

[Site](https://faiscastudios.com.br) · [Histórico](CHANGELOG.md) · help@faiscastudios.com.br

## Instalar

**Claude Code**

```
/plugin marketplace add FaiscaStudios/faisca-studios-skills
/plugin install faisca-studios@faisca-studios
```

**App do Claude:** em Plugins, adicione o marketplace `FaiscaStudios/faisca-studios-skills` e instale o Faísca Studios.

**Outros assistentes:** copie a pasta da skill que quiser e conecte o Faísca Studios em `https://faiscastudios.com.br/mcp`.

Use uma conversa normal: no modo anônimo do Claude, as skills não aparecem.

Entre com a sua conta quando o assistente pedir. Se você já tinha conectado o Faísca Studios antes, deixe só uma conexão ativa.

## Primeira mensagem

> Acabei de instalar o Faísca Studios. O que eu posso criar?

## A equipe

### Para começar

| Skill | O que faz |
|---|---|
| [`comece-aqui`](skills/comece-aqui/SKILL.md) | Apresenta a equipe e responde dúvidas de uso. |
| [`primeiro-video`](skills/primeiro-video/SKILL.md) | Três perguntas e o primeiro clipe pronto. |
| [`menu-de-formatos`](skills/menu-de-formatos/SKILL.md) | 50 formatos para escolher por número. |
| [`controle-de-creditos`](skills/controle-de-creditos/SKILL.md) | Mostra o custo e acha onde economizar. |

### Os dez especialistas

| Skill | O que faz |
|---|---|
| [`produtor`](skills/produtor/SKILL.md) | Conduz o vídeo inteiro, na ordem certa. |
| [`espiao-de-anuncios`](skills/espiao-de-anuncios/SKILL.md) | Estuda uma referência e refaz o formato com conteúdo seu. |
| [`roteirista`](skills/roteirista/SKILL.md) | Escreve cenas, falas e tempos. |
| [`criador-de-aberturas`](skills/criador-de-aberturas/SKILL.md) | Cria cinco começos diferentes para o mesmo vídeo. |
| [`criador-de-personagens`](skills/criador-de-personagens/SKILL.md) | Mantém o personagem igual em todas as cenas. |
| [`criador-de-cenarios`](skills/criador-de-cenarios/SKILL.md) | Cria lugares e objetos que se repetem. |
| [`diretor`](skills/diretor/SKILL.md) | Gera cada cena com o modelo certo. |
| [`editor-de-video`](skills/editor-de-video/SKILL.md) | Junta tudo, com legenda e trilha. |
| [`tradutor`](skills/tradutor/SKILL.md) | Leva o vídeo para outro idioma. |
| [`revisor`](skills/revisor/SKILL.md) | Confere antes de publicar. |

### Receitas de vídeo

| Skill | O que faz |
|---|---|
| [`video-de-empresa`](skills/video-de-empresa/SKILL.md) | Anúncio curto para o seu negócio. |
| [`apresentador`](skills/apresentador/SKILL.md) | Alguém falando para a câmera, com fala exata. |
| [`historia-animada`](skills/historia-animada/SKILL.md) | História com personagens que falam. |
| [`video-viral`](skills/video-viral/SKILL.md) | Bichos, objetos e absurdos do dia a dia. |
| [`video-de-imovel`](skills/video-de-imovel/SKILL.md) | Imóvel ou lançamento a partir de fotos reais. |
| [`mensagem-de-fe`](skills/mensagem-de-fe/SKILL.md) | História bíblica, parábola, palavra ou oração. |
| [`serie`](skills/serie/SKILL.md) | Um vídeo aprovado vira vários episódios. |

### Receitas de imagem

| Skill | O que faz |
|---|---|
| [`carrossel`](skills/carrossel/SKILL.md) | Post para deslizar, com as artes prontas. |
| [`imagem-de-anuncio`](skills/imagem-de-anuncio/SKILL.md) | Uma imagem que vende. |

### Depois de postar

| Skill | O que faz |
|---|---|
| [`leitor-de-resultados`](skills/leitor-de-resultados/SKILL.md) | Lê os números e diz o que mudar. |

## Exemplos

> Quero um vídeo de 20 segundos para a minha cafeteria. Me mostre o custo antes.

> Crie uma história de 30 segundos sobre uma avó que espera uma ligação.

> Junte estas três cenas na vertical, com legenda amarela.

> A voz do avô mudou na cena 2. Refaz com a mesma voz da cena 1.

> Faça um carrossel com cinco cuidados para quem vai alugar na praia.

> Postei ontem e parou em 300 visualizações. Olha o print: o que eu mudo?

## Programas incluídos

Rodam no computador ou no ambiente do assistente e não gastam créditos.

| Programa | Faz | Precisa de |
|---|---|---|
| `montar.py` | junta cenas, legenda e trilha | ffmpeg |
| `conferir.py` | acha tela preta, imagem parada, silêncio e volume estranho | ffmpeg |
| `estudar.py` | separa as tomadas e mede o ritmo | ffmpeg |
| `fazer_arte.py` | desenha textos em imagens e carrosséis | Pillow |

Testes: `python -m unittest discover -s tests`

## Créditos

Instalar é grátis. Gerar imagem, vídeo e áudio usa os créditos da sua conta, e o assistente mostra o preço e espera o seu sim. Use só imagens, vozes e músicas que você tem direito de usar.

## Direitos

© 2026 VEX 360 Consultoria Ltda. Clientes do Faísca Studios podem instalar e usar estas skills. A marca e a logo pertencem à empresa.
