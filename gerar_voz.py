#!/usr/bin/env python3
"""Gera narração WAV em português brasileiro usando Piper e a voz masculina Cadu.

Uso:
  python gerar_voz.py --texto "Olá, este é um teste."
  python gerar_voz.py --arquivo roteiro.txt --saida narracao.wav

Requer: python -m pip install piper-tts
O modelo de voz é baixado automaticamente na primeira execução.
"""
import argparse
import os
import subprocess
import sys
import urllib.request

BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR/cadu/medium/"
MODEL = "pt_BR-cadu-medium.onnx"
CONFIG = MODEL + ".json"


def baixar(url, destino):
    if os.path.exists(destino) and os.path.getsize(destino) > 100_000:
        return
    print(f"Baixando {os.path.basename(destino)}...", flush=True)
    req = urllib.request.Request(url, headers={"User-Agent": "TerraShortsTTS/1.0"})
    with urllib.request.urlopen(req, timeout=90) as resposta, open(destino, "wb") as arquivo:
        while True:
            bloco = resposta.read(1024 * 1024)
            if not bloco:
                break
            arquivo.write(bloco)
    if os.path.getsize(destino) < 100_000:
        raise RuntimeError("O arquivo de voz baixado parece incompleto.")


def main():
    parser = argparse.ArgumentParser(description="Transforma texto em narração masculina PT-BR.")
    origem = parser.add_mutually_exclusive_group(required=True)
    origem.add_argument("--texto", help="Texto que será narrado.")
    origem.add_argument("--arquivo", help="Arquivo .txt em UTF-8 com o roteiro.")
    parser.add_argument("--saida", default="narracao.wav", help="Arquivo WAV de saída.")
    args = parser.parse_args()

    texto = args.texto if args.texto is not None else open(args.arquivo, encoding="utf-8").read()
    texto = texto.strip()
    if not texto:
        parser.error("O texto está vazio.")

    baixar(BASE + MODEL, MODEL)
    baixar(BASE + CONFIG, MODEL + ".json")

    comando = [sys.executable, "-m", "piper", "--model", MODEL, "--output_file", args.saida]
    subprocess.run(comando, input=texto.encode("utf-8"), check=True)
    if not os.path.exists(args.saida) or os.path.getsize(args.saida) < 1000:
        raise RuntimeError("O Piper não gerou um áudio válido.")
    print(f"Áudio criado: {args.saida}")


if __name__ == "__main__":
    main()
