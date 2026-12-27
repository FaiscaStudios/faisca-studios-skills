#!/usr/bin/env python3
"""Mede um vídeo pronto e aponta defeitos técnicos. Precisa de Python 3.9+ e ffmpeg."""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys


def ff(argumentos):
    return subprocess.run(argumentos, capture_output=True, text=True)


def trechos(texto, inicio, fim, total):
    comecos = [max(0.0, float(x)) for x in re.findall(inicio + r"\s*(-?[\d.]+)", texto)]
    finais = [float(x) for x in re.findall(fim + r"\s*(-?[\d.]+)", texto)]
    return [(c, finais[i] if i < len(finais) else total) for i, c in enumerate(comecos)]


def main():
    p = argparse.ArgumentParser(description="Confere um vídeo pronto.")
    p.add_argument("video")
    p.add_argument("--folha", help="salva uma imagem com quadros do vídeo")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("Erro: instale o ffmpeg")
    if not os.path.isfile(a.video):
        sys.exit(f"Erro: não achei {a.video}")
    sonda = ff(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,avg_frame_rate:format=duration", "-of", "json", a.video])
    if sonda.returncode:
        sys.exit("Erro: o arquivo não abre como vídeo")
    info = json.loads(sonda.stdout)
    imagem = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not imagem:
        sys.exit("Erro: o arquivo não tem imagem")
    som = any(s["codec_type"] == "audio" for s in info["streams"])
    total = float(info["format"]["duration"])
    r = {"duracao": round(total, 2), "largura": imagem["width"], "altura": imagem["height"], "tem_som": som, "avisos": []}
    avisar = lambda segundo, texto: r["avisos"].append({"segundo": round(segundo, 1), "problema": texto})

    leitura = ff(["ffmpeg", "-hide_banner", "-i", a.video, "-vf", "blackdetect=d=0.3:pix_th=0.08,freezedetect=n=-55dB:d=1.5", "-an", "-f", "null", "-"]).stderr
    pretos = trechos(leitura, "black_start:", "black_end:", total)
    for i, f in pretos:
        # Escurecer no fim é escolha comum de edição.
        if f < total - 0.2:
            avisar(i, f"tela preta por {f - i:.1f} s")
    for i, f in trechos(leitura, "freeze_start:", "freeze_end:", total):
        if not any(pi <= i + 0.2 and f <= pf + 0.2 for pi, pf in pretos):
            avisar(i, f"imagem parada por {f - i:.1f} s")
    if som:
        leitura = ff(["ffmpeg", "-hide_banner", "-i", a.video, "-af", "silencedetect=n=-45dB:d=2,ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr
        for i, f in trechos(leitura, "silence_start:", "silence_end:", total):
            avisar(i, f"silêncio por {f - i:.1f} s")
        resumo = leitura[leitura.rfind("Summary:"):]
        volume, pico = re.search(r"I:\s*(-?[\d.]+|-inf) LUFS", resumo), re.search(r"Peak:\s*(-?[\d.]+|-inf) dBFS", resumo)
        v = float(volume[1]) if volume else -math.inf
        r["volume_lufs"] = v if math.isfinite(v) else None
        if v < -24:
            avisar(0, "som muito baixo")
        elif v > -9:
            avisar(0, "som muito alto")
        if pico and float(pico[1]) > -0.1:
            avisar(0, "o som pode estar estourando")
    else:
        avisar(0, "o vídeo não tem som")
    if min(r["largura"], r["altura"]) < 720:
        avisar(0, f"resolução baixa para postar: {r['largura']}x{r['altura']}")
    r["avisos"].sort(key=lambda x: x["segundo"])

    if a.folha:
        quadros = min(30, max(6, math.ceil(total)))
        feito = ff(["ffmpeg", "-y", "-v", "error", "-i", a.video, "-vf", f"fps={quadros / total:.6f},scale=240:-2,tile=6x{math.ceil(quadros / 6)}:padding=6", "-frames:v", "1", a.folha])
        if feito.returncode:
            sys.exit("Erro: não consegui criar a folha de quadros")
        r["folha"] = a.folha
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    print(f"{r['duracao']} s, {r['largura']}x{r['altura']}, {'com' if som else 'sem'} som" + (f", volume {r['volume_lufs']} LUFS" if r.get("volume_lufs") is not None else ""))
    for x in r["avisos"]:
        print(f"- {x['segundo']} s: {x['problema']}")
    if not r["avisos"]:
        print("Nenhum defeito técnico encontrado.")
    print("Falta olhar os quadros e ouvir o som.")


if __name__ == "__main__":
    main()
