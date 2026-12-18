#!/usr/bin/env python3
"""Gera thumbnails originais com análise multimodal dos frames do vídeo via Gemini."""
import argparse
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageEnhance

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

def run(cmd):
    return subprocess.check_output(cmd, stderr=subprocess.PIPE)

def frames(video, workdir):
    paths = []
    for i, position in enumerate(("15%", "50%", "85%"), 1):
        path = Path(workdir) / f"thumb-frame-{i}.jpg"
        run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0", "-i", video,
             "-vf", f"select=eq(n\\,0),scale=768:-1", "-frames:v", "1", str(path)]) if False else None
        # Seek relativo à duração para obter amostras distribuídas.
        duration = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "default=noprint_wrappers=1:nokey=1", video]).decode().strip())
        seconds = duration * (int(position[:-1]) / 100)
        run(["ffmpeg", "-y", "-ss", str(seconds), "-i", video, "-frames:v", "1",
             "-vf", "scale=768:-1", "-q:v", "4", str(path)])
        if not path.exists() or path.stat().st_size < 1000:
            raise RuntimeError(f"Não foi possível extrair o frame de análise {i}.")
        paths.append(path)
    return paths

def font_for(size):
    candidates = [
        os.getenv("THUMB_FONT", ""),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()

def create_thumbnail(video, title, context, output, api_key, model):
    workdir = str(Path(output).parent)
    frame_paths = frames(video, workdir)
    ratio = "9:16" if "short" in Path(video).name.lower() else "16:9"
    prompt = (
        "Analise visualmente os frames anexados e o contexto textual. Identifique o assunto real "
        "do vídeo e crie UMA thumbnail original, não uma colagem nem uma captura de tela. "
        "A imagem deve representar fielmente o tema, com uma cena visual forte, cinematográfica, "
        "fotorealista, composição simples, sujeito principal evidente, alto contraste, fundo escuro "
        "e pequenos detalhes verde-limão. Não invente elementos incompatíveis com o vídeo. "
        "Não escreva palavras, letras, números, logotipos ou marcas na imagem; o texto será aplicado "
        "separadamente para evitar erros ortográficos. Evite aparência genérica de IA. "
        f"Formato de tela {ratio}. Título do vídeo: {title}. Contexto/roteiro: {context[:7000]}"
    )
    parts = [{"text": prompt}]
    for path in frame_paths:
        raw = path.read_bytes()
        parts.append({"inline_data": {"mime_type": "image/jpeg",
                                      "data": base64.b64encode(raw).decode("ascii")}})
    payload = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"],
            "imageConfig": {"aspectRatio": ratio, "imageSize": "2K"}
        }
    }
    request = urllib.request.Request(
        API_URL.format(model=model),
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:1000]
        raise RuntimeError(f"API de imagem respondeu HTTP {exc.code}: {detail}") from None
    image_data = None
    for candidate in result.get("candidates", []):
        for part in candidate.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                image_data = base64.b64decode(inline["data"])
                break
        if image_data:
            break
    if not image_data:
        raise RuntimeError("O modelo não retornou uma imagem. Nenhuma thumbnail foi criada.")
    image = Image.open(BytesIO(image_data)).convert("RGB")
    # Normaliza a proporção exata para o formato do vídeo.
    target = (720, 1280) if ratio == "9:16" else (1280, 720)
    image = ImageOps.fit(image, target, method=Image.Resampling.LANCZOS)
    image = ImageEnhance.Contrast(image).enhance(1.12)
    image = ImageEnhance.Color(image).enhance(1.08)
    draw = ImageDraw.Draw(image, "RGBA")
    # Faixa inferior com gradiente escuro para legibilidade.
    overlay = Image.new("RGBA", target, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    start_y = int(target[1] * (0.64 if ratio == "9:16" else 0.60))
    for y in range(start_y, target[1]):
        alpha = int(15 + 185 * ((y - start_y) / max(1, target[1] - start_y)))
        od.line((0, y, target[0], y), fill=(3, 8, 13, alpha))
    image = Image.alpha_composite(image.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(image)
    clean_title = " ".join(title.split()).strip()
    words = clean_title.split()
    # Título curto derivado do título original; limite de três linhas.
    lines, line = [], ""
    max_width = int(target[0] * 0.86)
    size = 68 if ratio == "9:16" else 66
    f = font_for(size)
    for word in words:
        candidate = (line + " " + word).strip()
        if draw.textlength(candidate, font=f) <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    while len(lines) > 3 and size > 40:
        size -= 4
        f = font_for(size)
        lines, line = [], ""
        for word in words:
            candidate = (line + " " + word).strip()
            if draw.textlength(candidate, font=f) <= max_width:
                line = candidate
            else:
                if line: lines.append(line)
                line = word
        if line: lines.append(line)
    lines = lines[:3]
    line_h = size + 13
    y = int(target[1] * (0.70 if ratio == "9:16" else 0.68))
    if y + len(lines) * line_h > target[1] - 28:
        y = target[1] - 28 - len(lines) * line_h
    for index, text in enumerate(lines):
        color = (190, 255, 70, 255) if index == 0 else (255, 255, 255, 255)
        draw.text((int(target[0] * 0.07) + 3, y + 4), text, font=f,
                  fill=(0, 0, 0, 230), stroke_width=3, stroke_fill=(0, 0, 0, 230))
        draw.text((int(target[0] * 0.07), y), text, font=f, fill=color,
                  stroke_width=1, stroke_fill=(0, 0, 0, 180))
        y += line_h
    image.convert("RGB").save(output, "JPEG", quality=93, optimize=True)
    print(f"Thumbnail original gerada: {output} ({target[0]}x{target[1]})")

if __name__ == "__main__":
    from PIL import ImageOps
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--context", default="")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise SystemExit("Secret GEMINI_API_KEY ausente. Configure-o em Settings > Secrets and variables > Actions.")
    model = os.getenv("GEMINI_IMAGE_MODEL", "gemini-3.1-flash-image")
    create_thumbnail(args.video, args.title, args.context, args.output, key, model)
