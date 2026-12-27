#!/usr/bin/env python3
"""Desenha textos em artes de post e carrossel. Precisa de Python 3.9+ e Pillow (pip install pillow)."""
import argparse
import json
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    sys.exit("Erro: instale o Pillow com: pip install pillow")

TAMANHOS = {"4:5": (1080, 1350), "1:1": (1080, 1080), "9:16": (1080, 1920), "16:9": (1920, 1080)}
CORES = {"fundo": "#0B1020", "texto": "#FFF4E6", "destaque": "#D1FE17"}
FONTES = ["DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
          "Arial Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "arialbd.ttf", "C:/Windows/Fonts/arialbd.ttf"]
CAMPOS = {"titulo", "texto", "selo", "preco", "fundo", "posicao"}


class NaoCabe(Exception):
    pass


def achar_fonte(escolhida):
    for caminho in [escolhida] if escolhida else FONTES:
        try:
            ImageFont.truetype(caminho, 20)
            return caminho
        except OSError:
            continue
    sys.exit("Erro: não achei a fonte. Informe um arquivo .ttf com --fonte")


def quebrar(desenho, texto, fonte, largura):
    linhas = []
    for paragrafo in texto.split("\n"):
        atual = ""
        for palavra in paragrafo.split():
            teste = f"{atual} {palavra}".strip()
            if desenho.textlength(teste, font=fonte) <= largura:
                atual = teste
                continue
            if desenho.textlength(palavra, font=fonte) > largura:
                return None
            linhas.append(atual)
            atual = palavra
        linhas.append(atual)
    return linhas


def encaixar(desenho, texto, caminho, maior, menor, largura, max_linhas):
    """Maior letra que cabe. O limite de baixo garante leitura no celular."""
    for tamanho in range(maior, menor - 1, -2):
        fonte = ImageFont.truetype(caminho, tamanho)
        linhas = quebrar(desenho, texto, fonte, largura)
        if linhas and len(linhas) <= max_linhas:
            return fonte, linhas, round(tamanho * 1.18)
    raise NaoCabe(texto)


def contraste(cor):
    r, g, b = (int(cor[i:i + 2], 16) for i in (1, 3, 5))
    return "#0B1020" if (r * 299 + g * 587 + b * 114) / 1000 > 140 else "#FFFFFF"


def desenhar(arte, tamanho, cores, fonte, assinatura, base):
    largura, altura = tamanho
    margem = round(largura * 0.085)
    # Em tela cheia os botões da rede cobrem o topo e a base.
    topo, pe = (round(altura * 0.13), round(altura * 0.2)) if altura / largura > 1.6 else (margem, margem)
    imagem = Image.new("RGB", tamanho, cores["fundo"])
    if arte.get("fundo"):
        with Image.open(os.path.join(base, arte["fundo"])) as foto:
            imagem = ImageOps.fit(ImageOps.exif_transpose(foto).convert("RGB"), tamanho)
    medir = ImageDraw.Draw(imagem)
    util, blocos = largura - 2 * margem, []
    if arte.get("selo"):
        f, linhas, passo = encaixar(medir, str(arte["selo"]), fonte, 40, 28, util - 56, 1)
        blocos.append(("selo", f, linhas, passo, passo + 28, 30))
    if arte.get("titulo"):
        f, linhas, passo = encaixar(medir, arte["titulo"], fonte, 108, 56, util, 4)
        blocos.append(("titulo", f, linhas, passo, passo * len(linhas), 30))
    if arte.get("texto"):
        f, linhas, passo = encaixar(medir, arte["texto"], fonte, 48, 34, util, 6)
        blocos.append(("texto", f, linhas, passo, passo * len(linhas), 40))
    if arte.get("preco"):
        f, linhas, passo = encaixar(medir, arte["preco"], fonte, 96, 52, util - 64, 1)
        blocos.append(("preco", f, linhas, passo, passo + 36, 0))
    if not blocos:
        raise ValueError("a arte não tem titulo, texto, selo nem preco")
    total = sum(b[4] for b in blocos) + sum(b[5] for b in blocos[:-1])
    rodape = 56 if assinatura else 0
    livre = altura - topo - pe - rodape
    if total > livre:
        raise NaoCabe(arte.get("titulo") or arte.get("texto"))
    posicao = arte.get("posicao", "baixo")
    y = {"topo": topo, "centro": topo + (livre - total) // 2, "baixo": topo + livre - total}[posicao]

    if arte.get("fundo"):
        # Véu da cor de fundo atrás do texto, para ler sobre qualquer foto.
        mascara = Image.new("L", (1, altura), 0)
        for linha in range(altura):
            fora = max(y - 40 - linha, linha - (y + total + 40), 0)
            forca = max(0.0, 1 - fora / 220) * 205
            if assinatura and linha > altura - pe - rodape - 60:
                forca = max(forca, 170)
            mascara.putpixel((0, linha), round(forca))
        imagem.paste(Image.new("RGB", tamanho, cores["fundo"]), (0, 0), mascara.resize(tamanho))

    d = ImageDraw.Draw(imagem)
    for tipo, f, linhas, passo, alto, depois in blocos:
        if tipo in ("selo", "preco"):
            folga = 28 if tipo == "selo" else 32
            caixa = d.textlength(linhas[0], font=f) + 2 * folga
            d.rounded_rectangle((margem, y, margem + caixa, y + alto), radius=16, fill=cores["destaque"])
            d.text((margem + folga, y + alto / 2), linhas[0], font=f, fill=contraste(cores["destaque"]), anchor="lm")
        else:
            for i, linha in enumerate(linhas):
                d.text((margem, y + i * passo), linha, font=f, fill=cores["texto"])
        y += alto + depois
    if assinatura:
        d.text((margem, altura - pe), assinatura, font=ImageFont.truetype(fonte, 30), fill=cores["destaque"], anchor="ls")
    return imagem


def main():
    p = argparse.ArgumentParser(description="Desenha textos em artes de post e carrossel.")
    p.add_argument("arquivo", help="arquivo .json com as artes")
    p.add_argument("--pasta", required=True, help="onde salvar as imagens")
    p.add_argument("--fonte", help="arquivo .ttf")
    a = p.parse_args()
    try:
        with open(a.arquivo, encoding="utf-8") as f:
            dados = json.load(f)
    except (OSError, ValueError) as erro:
        sys.exit(f"Erro: não consegui ler {a.arquivo}: {erro}")
    formato, artes = dados.get("formato", "4:5"), dados.get("artes") or []
    if formato not in TAMANHOS:
        sys.exit(f"Erro: formato {formato} não existe. Use {', '.join(TAMANHOS)}")
    if not artes:
        sys.exit("Erro: a lista de artes está vazia")
    cores, fonte = {**CORES, **dados.get("cores", {})}, achar_fonte(a.fonte)
    base, prontas, falhas = os.path.dirname(os.path.abspath(a.arquivo)), [], []
    for numero, arte in enumerate(artes, 1):
        try:
            sobra = set(arte) - CAMPOS
            if sobra:
                raise ValueError(f"campo desconhecido: {', '.join(sorted(sobra))}")
            if arte.get("posicao", "baixo") not in ("topo", "centro", "baixo"):
                raise ValueError("posicao deve ser topo, centro ou baixo")
            prontas.append(desenhar(arte, TAMANHOS[formato], cores, fonte, dados.get("assinatura"), base))
        except NaoCabe as erro:
            falhas.append(f'arte {numero}: o texto não cabe com letra legível. Corte palavras em "{str(erro)[:60]}"')
        except (ValueError, OSError) as erro:
            falhas.append(f"arte {numero}: {erro}")
    if falhas:
        sys.exit("Erro: nada foi salvo.\n" + "\n".join(falhas))
    os.makedirs(a.pasta, exist_ok=True)
    for numero, imagem in enumerate(prontas, 1):
        caminho = os.path.join(a.pasta, f"arte-{numero:02d}.png")
        imagem.save(caminho)
        print(caminho)


if __name__ == "__main__":
    main()
