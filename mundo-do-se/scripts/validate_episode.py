#!/usr/bin/env python3
"""Valida o manifesto do piloto sem renderizar ou publicar conteúdo."""
import json
from pathlib import Path

manifest = Path("mundo-do-se/episode01.json")
data = json.loads(manifest.read_text(encoding="utf-8"))
scenes = data.get("scenes", [])
total = sum(int(scene.get("duration_seconds", 0)) for scene in scenes)
minimum = int(data.get("minimum_duration_seconds", 1200))
questions = data.get("ending_questions", [])
errors = []
if total < minimum:
    errors.append(f"Duração planejada {total}s abaixo do mínimo {minimum}s.")
if len(questions) != 3:
    errors.append(f"Esperadas exatamente 3 perguntas finais; encontradas {len(questions)}.")
if not data.get("characters") or not any(c.get("id") == "narrator" for c in data["characters"]):
    errors.append("Elenco precisa incluir narrador.")
if data.get("publishing", {}).get("enabled") is not False:
    errors.append("Publicação deve permanecer desativada nesta etapa.")
if not scenes:
    errors.append("Manifesto sem cenas.")
if errors:
    raise SystemExit("\n".join(errors))
print(f"MANIFESTO_OK: {len(scenes)} cenas, {total}s ({total/60:.1f} min), 3 perguntas, publicação desativada.")
