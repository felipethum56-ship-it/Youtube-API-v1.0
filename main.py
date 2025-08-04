from fastapi import FastAPI, Query
from googleapiclient.discovery import build
import os

app = FastAPI()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID_FIXO = "UCmS1l0kzvX0vq2jqfXUWA4w"  # Datamine Software

def youtube_search(channel_id: str, query: str, max_results: int = 5):
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
    search_response = youtube.search().list(
        q=query,
        channelId=channel_id,
        part="id,snippet",
        maxResults=max_results,
        type="video"
    ).execute()

    return [
        {
            "title": item["snippet"]["title"],
            "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}",
            "description": item["snippet"]["description"]
        }
        for item in search_response.get("items", [])
    ]

@app.get("/buscar-youtube")
def buscar_youtube(termo: str = Query(...)):
    try:
        return {"resultados": youtube_search(CHANNEL_ID_FIXO, termo)}
    except Exception as e:
        return {"erro": str(e)}