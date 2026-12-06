#!/usr/bin/env python3
"""Extrai e edita Shorts de VODs autorizados usando yt-dlp, faster-whisper e FFmpeg."""
import argparse, json, os, re, subprocess, sys
from pathlib import Path

def run(cmd):
    print("+", " ".join(map(str, cmd)), flush=True)
    subprocess.run(cmd, check=True)

def timestamp(s):
    h=int(s//3600); m=int((s%3600)//60); sec=s%60
    return f"{h:02d}:{m:02d}:{sec:06.3f}"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--url", required=True)
    p.add_argument("--count", type=int, default=3)
    p.add_argument("--min", dest="min_dur", type=int, default=20)
    p.add_argument("--max", dest="max_dur", type=int, default=55)
    p.add_argument("--out", default="saida_lives")
    a=p.parse_args()
    if os.getenv("AUTHORIZED_USE") != "true":
        sys.exit("ERRO: confirme autorização de uso no formulário do workflow.")
    if not (1 <= a.count <= 5 and 15 <= a.min_dur <= a.max_dur <= 60):
        sys.exit("Parâmetros inválidos: quantidade 1–5; duração 15–60s.")
    if not re.match(r"^https://(www\\.)?(youtube\\.com|youtu\\.be|twitch\\.tv)/", a.url):
        sys.exit("URL não suportada. Use VOD público do YouTube ou Twitch.")
    out=Path(a.out); out.mkdir(parents=True, exist_ok=True)
    src=out/"fonte.mp4"
    # yt-dlp respeita as permissões e restrições da plataforma; não usa cookies nem bypass.
    run(["yt-dlp","--no-playlist","--match-filter","duration <= 10800",
         "-f","bv*[height<=1080]+ba/b[height<=1080]","--merge-output-format","mp4",
         "-o",str(src),a.url])
    if not src.exists():
        candidates=list(out.glob("fonte.*"))
        if not candidates: sys.exit("Download não gerou arquivo de vídeo.")
        src=candidates[0]
    audio=out/"audio.wav"
    run(["ffmpeg","-y","-i",str(src),"-vn","-ac","1","-ar","16000","-c:a","pcm_s16le",str(audio)])
    from faster_whisper import WhisperModel
    model=WhisperModel("base", device="cpu", compute_type="int8")
    segments, info=model.transcribe(str(audio), language="pt", vad_filter=True,
                                    word_timestamps=True, beam_size=3)
    segs=[]
    for s in segments:
        txt=s.text.strip()
        if txt: segs.append({"start":float(s.start),"end":float(s.end),"text":txt})
    if not segs: sys.exit("Não foi possível transcrever o áudio.")
    (out/"transcricao.json").write_text(json.dumps(segs,ensure_ascii=False,indent=2),encoding="utf-8")

    # Pontuação heurística: completude, perguntas, reação e palavras de ênfase.
    hooks=re.compile(r"\b(olha|repara|imagina|inacreditável|impressionante|absurdo|nunca|primeira vez|segredo|por isso|aconteceu|descobri|melhor|pior|como assim|sério|caramba|atenção)\b",re.I)
    candidates=[]
    for i,s in enumerate(segs):
        for j in range(i+1,min(i+18,len(segs))+1):
            e=segs[j-1]
            dur=e["end"]-s["start"]
            if dur<a.min_dur: continue
            if dur>a.max_dur: break
            text=" ".join(x["text"] for x in segs[i:j])
            words=len(text.split())
            if words<25: continue
            score=len(hooks.findall(text))*2 + text.count("?")*1.5 + text.count("!") + min(words/45,2)
            if re.search(r"[.!?…][\"')\]]?$",text): score+=1
            candidates.append({"start":s["start"],"end":e["end"],"text":text,"score":score})
    candidates.sort(key=lambda x:x["score"],reverse=True)
    chosen=[]
    for c in candidates:
        if all(c["end"] <= x["start"]-3 or c["start"] >= x["end"]+3 for x in chosen):
            chosen.append(c)
        if len(chosen)>=a.count: break
    if not chosen: sys.exit("Nenhum trecho adequado encontrado; tente duração menor ou outra live.")
    chosen.sort(key=lambda x:x["start"])
    report=[]
    for n,c in enumerate(chosen,1):
        start,end=c["start"],c["end"]
        raw=out/f"corte_{n:02d}.mp4"
        srt=out/f"legendas_{n:02d}.srt"
        final=out/f"short_{n:02d}.mp4"
        rows=[]
        for s in segs:
            if s["end"]<=start or s["start"]>=end: continue
            st=max(0,s["start"]-start); en=min(end-start,s["end"]-start)
            def stime(v):
                ms=int(v*1000); hh=ms//3600000; mm=(ms%3600000)//60000; ss=(ms%60000)//1000; mmm=ms%1000
                return f"{hh:02}:{mm:02}:{ss:02},{mmm:03}"
            rows.append(f"{len(rows)+1}\n{stime(st)} --> {stime(en)}\n{s['text']}\n")
        srt.write_text("\n".join(rows),encoding="utf-8")
        # Crop vertical central; subtitles are burned in; no music added to avoid rights issues.
        run(["ffmpeg","-y","-ss",timestamp(start),"-i",str(src),"-t",f"{end-start:.3f}",
             "-vf",f"scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,subtitles={srt}:force_style='FontName=DejaVu Sans,FontSize=18,Bold=1,Outline=2,Shadow=1,Alignment=2,MarginV=150'",
             "-af","loudnorm=I=-16:TP=-1.5:LRA=11","-c:v","libx264","-preset","veryfast","-crf","21",
             "-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart",str(final)])
        if not final.exists() or final.stat().st_size<100000: sys.exit(f"Render inválido: {final}")
        report.append({"arquivo":final.name,"inicio":timestamp(start),"fim":timestamp(end),"pontuacao":c["score"],"transcricao":c["text"]})
    (out/"MOMENTOS_SELECIONADOS.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    (out/"LEIA-ME.txt").write_text("Shorts editados automaticamente. Revise contexto, legendas, direitos e enquadramento antes de publicar.\nOs cortes são sugestões algorítmicas; a pontuação não garante que sejam os melhores momentos.\n",encoding="utf-8")
    print(f"Concluído: {len(report)} Shorts em {out}")

if __name__=="__main__": main()
