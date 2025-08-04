# Datamine YouTube API

API simples em FastAPI que busca vídeos do canal oficial da Datamine no YouTube com base em um termo de busca.

## Endpoints

### `GET /buscar-youtube?termo=...`

Retorna uma lista de vídeos do canal Datamine que contenham o termo informado.

## Variáveis de Ambiente

- `YOUTUBE_API_KEY`: chave de API da YouTube Data API v3.