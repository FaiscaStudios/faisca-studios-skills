#!/usr/bin/env python3
"""Junta clipes em um vídeo só, com legenda e trilha opcionais. Precisa de Python 3.9+ e ffmpeg."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

VOLUME = -16.0  # LUFS, o volume comum das redes
# Letra e margem de baixo em partes de 288, a altura que o ffmpeg usa para .srt.
LEGENDA = {"9:16": (9, 84), "4:5": (11, 40), "1:1": (12, 28), "16:9": (15, 22)}
CORES = {"branca": "&H00FFFFFF", "amarela": "&H0000E6FF"}
TAMANHOS = {"9:16": (1080, 1920), "1:1": (1080, 1080), "4:5": (1080, 1350), "16:9": (1920, 1080)}


def parar(mensagem):
    sys.exit(f"Erro: {mensagem}")


def rodar(comando, pasta=None):
    feito = subprocess.run(comando, cwd=pasta, capture_output=True, text=True)
    if feito.returncode:
        parar("o ffmpeg não conseguiu montar.\n" + feito.stderr[-1500:])
    return feito.stdout


def examinar(arquivo):
    if not os.path.isfile(arquivo):
        parar(f"não achei o arquivo {arquivo}")
    dados = json.loads(rodar(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type:format=duration", "-of", "json", arquivo]))
    tipos = {faixa["codec_type"] for faixa in dados.get("streams", [])}
    return float(dados["format"].get("duration", 0)), "video" in tipos, "audio" in tipos


def ganho(arquivo, inicio, fim):
    """Quantos decibéis faltam para o volume padrão. Clipe quase mudo fica como está."""
    feito = subprocess.run(["ffmpeg", "-hide_banner", "-i", arquivo, "-vn", "-af", f"atrim={inicio}:{fim},ebur128", "-f", "null", "-"], capture_output=True, text=True)
    medido = re.search(r"I:\s*(-?[\d.]+) LUFS", feito.stderr[feito.stderr.rfind("Summary:"):])
    if not medido or float(medido[1]) < -45:
        return 0.0
    return max(-12.0, min(12.0, VOLUME - float(medido[1])))


def ler_cortes(textos, total):
    cortes = {}
    for texto in textos:
        try:
            numero, inicio, fim = texto.split(":")
            numero, inicio, fim = int(numero), float(inicio), float(fim)
        except ValueError:
            parar(f'corte "{texto}" inválido. Use N:INICIO:FIM, como 2:0.5:4')
        if not 1 <= numero <= total or inicio < 0 or fim <= inicio:
            parar(f'corte "{texto}" fora do possível')
        cortes[numero] = (inicio, fim)
    return cortes


def main():
    p = argparse.ArgumentParser(description="Junta clipes em um vídeo só.")
    p.add_argument("clipes", nargs="+")
    p.add_argument("--saida", required=True)
    p.add_argument("--formato", choices=TAMANHOS, default="9:16")
    p.add_argument("--ajuste", choices=["cortar", "caber"], default="cortar")
    p.add_argument("--corte", action="append", default=[], metavar="N:INI:FIM")
    p.add_argument("--legenda", help="arquivo .srt")
    p.add_argument("--cor-legenda", choices=CORES, default="amarela")
    p.add_argument("--sem-nivelar", action="store_true", help="não iguala o volume dos clipes")
    p.add_argument("--trilha", help="arquivo de música")
    p.add_argument("--volume-trilha", type=float, default=0.25)
    a = p.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        parar("instale o ffmpeg para montar vídeos")
    saida = os.path.abspath(a.saida)
    entradas = [os.path.abspath(c) for c in a.clipes + ([a.trilha] if a.trilha else [])]
    if saida in entradas:
        parar("a saída não pode ter o mesmo nome de um arquivo de entrada")
    if a.legenda and not os.path.isfile(a.legenda):
        parar(f"não achei a legenda {a.legenda}")

    largura, altura = TAMANHOS[a.formato]
    cortes = ler_cortes(a.corte, len(a.clipes))
    comando, filtros, pares, total = ["ffmpeg", "-y", "-v", "error"], [], "", 0.0
    if a.ajuste == "cortar":
        quadro = f"scale={largura}:{altura}:force_original_aspect_ratio=increase,crop={largura}:{altura}"
    else:
        quadro = f"scale={largura}:{altura}:force_original_aspect_ratio=decrease,pad={largura}:{altura}:(ow-iw)/2:(oh-ih)/2"

    for i, clipe in enumerate(a.clipes):
        duracao, tem_video, tem_audio = examinar(clipe)
        if not tem_video:
            parar(f"{clipe} não tem imagem")
        inicio, fim = cortes.get(i + 1, (0.0, duracao))
        fim = min(fim, duracao)
        if fim <= inicio:
            parar(f"o corte do clipe {i + 1} começa depois do fim dele")
        tempo = fim - inicio
        total += tempo
        comando += ["-i", os.path.abspath(clipe)]
        filtros.append(f"[{i}:v]trim={inicio}:{fim},setpts=PTS-STARTPTS,{quadro},setsar=1,fps=30,format=yuv420p[v{i}]")
        if tem_audio:
            db = 0.0 if a.sem_nivelar else ganho(os.path.abspath(clipe), inicio, fim)
            suave = min(0.06, tempo / 4)
            filtros.append(f"[{i}:a]atrim={inicio}:{fim},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                           f"volume={db:.2f}dB,alimiter=limit=0.89:level=0,apad,atrim=0:{tempo},afade=t=in:d={suave},afade=t=out:st={tempo - suave}:d={suave}[a{i}]")
        else:
            filtros.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{tempo}[a{i}]")
        pares += f"[v{i}][a{i}]"
    filtros.append(f"{pares}concat=n={len(a.clipes)}:v=1:a=1[vj][aj]")
    video, audio = "[vj]", "[aj]"

    with tempfile.TemporaryDirectory() as pasta:
        if a.legenda:
            # Nome simples dentro da pasta temporária: evita problema com espaços e acentos no caminho.
            shutil.copy(a.legenda, os.path.join(pasta, "legenda.srt"))
            letra, base = LEGENDA[a.formato]
            estilo = (f"Fontname=Arial,Fontsize={letra},Bold=1,PrimaryColour={CORES[a.cor_legenda]},OutlineColour=&H00000000,"
                      f"Outline=0.7,Shadow=0,Alignment=2,MarginV={base},MarginL=40,MarginR=40")
            filtros.append(f"[vj]subtitles=legenda.srt:force_style='{estilo}'[vl]")
            video = "[vl]"
        if a.trilha:
            if not examinar(a.trilha)[2]:
                parar(f"{a.trilha} não tem som")
            n = len(a.clipes)
            comando += ["-stream_loop", "-1", "-i", os.path.abspath(a.trilha)]
            saida_suave = max(total - 1.5, 0)
            filtros.append("[aj]asplit[fala][guia]")
            filtros.append(f"[{n}:a]atrim=0:{total},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={a.volume_trilha},afade=t=out:st={saida_suave}:d=1.5[m]")
            filtros.append("[m][guia]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[mb]")
            filtros.append("[fala][mb]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[am]")
            audio = "[am]"
        comando += ["-filter_complex", ";".join(filtros), "-map", video, "-map", audio, "-t", f"{total}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-movflags", "+faststart", saida]
        rodar(comando, pasta)
    print(f"Pronto: {a.saida} ({total:.1f} s, {largura}x{altura}, {len(a.clipes)} clipes)")


if __name__ == "__main__":
    main()
