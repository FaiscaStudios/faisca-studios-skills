#!/usr/bin/env python3
"""Acha as trocas de cena, mede o ritmo e compara dois vídeos. Precisa de Python 3.9+ e ffmpeg."""
import argparse
import os
import re
import shutil
import statistics
import subprocess
import sys


def tomadas(video, sensibilidade):
    if not os.path.isfile(video):
        sys.exit(f"Erro: não achei {video}")
    sonda = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_type:format=duration", "-of", "csv=p=0", video], capture_output=True, text=True)
    if sonda.returncode or "video" not in sonda.stdout:
        sys.exit(f"Erro: {video} não abre como vídeo")
    total = float(sonda.stdout.split()[-1])
    feito = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-an", "-vf", f"select='gt(scene,{sensibilidade})',showinfo", "-f", "null", "-"], capture_output=True, text=True)
    marcas = [0.0]
    for tempo in (float(t) for t in re.findall(r"pts_time:([\d.]+)", feito.stderr)):
        # Duas trocas coladas costumam ser um clarão, não um corte.
        if tempo - marcas[-1] >= 0.25 and total - tempo >= 0.15:
            marcas.append(tempo)
    return list(zip(marcas, marcas[1:] + [total])), total


def resumo(lista, total):
    tempos = [f - i for i, f in lista]
    return {"duração": total, "tomadas": len(lista), "média por tomada": statistics.mean(tempos), "tomada mais longa": max(tempos), "primeira tomada": tempos[0]}


def main():
    p = argparse.ArgumentParser(description="Estuda o ritmo de um vídeo.")
    p.add_argument("video")
    p.add_argument("--pasta", help="salva um quadro de cada tomada")
    p.add_argument("--comparar", help="outro vídeo, para ver a diferença de ritmo")
    p.add_argument("--sensibilidade", type=float, default=0.3, help="de 0.1 (acha mais) a 0.6 (acha menos)")
    a = p.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("Erro: instale o ffmpeg")
    if not 0.05 <= a.sensibilidade <= 0.9:
        sys.exit("Erro: a sensibilidade vai de 0.05 a 0.9")
    lista, total = tomadas(a.video, a.sensibilidade)
    print("| Tomada | Começa | Termina | Dura |\n|---|---|---|---|")
    for n, (i, f) in enumerate(lista, 1):
        print(f"| {n} | {i:.1f} s | {f:.1f} s | {f - i:.1f} s |")
    if a.pasta:
        os.makedirs(a.pasta, exist_ok=True)
        for n, (i, f) in enumerate(lista, 1):
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{(i + f) / 2:.3f}", "-i", a.video, "-frames:v", "1", "-vf", "scale=-2:720", os.path.join(a.pasta, f"tomada-{n:02d}.jpg")], check=True)
        print(f"\nQuadros salvos em {a.pasta}")
    dados = resumo(lista, total)
    if not a.comparar:
        print("\n" + "; ".join(f"{k}: {v if isinstance(v, int) else format(v, '.1f') + ' s'}" for k, v in dados.items()))
        return
    outro = resumo(*tomadas(a.comparar, a.sensibilidade))
    print("\n| Medida | Este | Referência |\n|---|---|---|")
    for k, v in dados.items():
        mostrar = (lambda x: str(x)) if isinstance(v, int) else (lambda x: f"{x:.1f} s")
        print(f"| {k} | {mostrar(v)} | {mostrar(outro[k])} |")
    razao = dados["média por tomada"] / outro["média por tomada"]
    print("\nRitmo parecido." if 0.8 <= razao <= 1.25 else f"\nEste vídeo está {'mais lento' if razao > 1 else 'mais rápido'} que a referência.")


if __name__ == "__main__":
    main()
