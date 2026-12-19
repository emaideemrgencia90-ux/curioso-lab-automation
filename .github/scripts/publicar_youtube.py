#!/usr/bin/env python3
"""Upload de vídeos do Curioso Lab para o YouTube via OAuth 2.0."""
import argparse, os, re
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--video", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--thumbnail")
    args = p.parse_args()
    required = ("YOUTUBE_CLIENT_ID", "YOUTUBE_CLIENT_SECRET", "YOUTUBE_REFRESH_TOKEN")
    missing = [k for k in required if not os.environ.get(k)]
    if missing:
        raise SystemExit("Credenciais ausentes nos GitHub Secrets: " + ", ".join(missing))
    creds = Credentials(token=None, refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YOUTUBE_CLIENT_ID"],
        client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
        scopes=["https://www.googleapis.com/auth/youtube.upload"])
    creds.refresh(Request())
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    title = re.sub(r"\s+", " ", args.title).strip()[:100]
    body = args.description.strip()[:5000]
    tags = list(dict.fromkeys(re.findall(r"#([\wÀ-ÿ]+)", body)))[:20]
    request = yt.videos().insert(part="snippet,status", body={
        "snippet": {"title": title, "description": body, "tags": tags,
                    "categoryId": "27", "defaultLanguage": "pt-BR"},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}},
        media_body=MediaFileUpload(args.video, chunksize=8 * 1024 * 1024, resumable=True))
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print("Upload YouTube: {:.0f}%".format(status.progress() * 100))
    video_id = response["id"]
    print("Publicado no YouTube: https://www.youtube.com/watch?v=" + video_id)
    if args.thumbnail and os.path.isfile(args.thumbnail):
        yt.thumbnails().set(videoId=video_id,
            media_body=MediaFileUpload(args.thumbnail, mimetype="image/jpeg")).execute()
        print("Thumbnail personalizada enviada.")

if __name__ == "__main__":
    main()
