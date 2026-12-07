import json

import httpx
from app.config import TELEGRAM_BOT_TOKEN

TG_API = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"
_client: httpx.AsyncClient | None = None


class TelegramError(RuntimeError):
    def __init__(self, data: dict):
        super().__init__(f"Telegram {data.get('error_code')}: {data.get('description')}")
        self.error_code = data.get("error_code")


async def _get_client() -> httpx.AsyncClient:
    global _client
    if _client is None or _client.is_closed:
        _client = httpx.AsyncClient(timeout=30.0)
    return _client


async def send_rich(chat_id: int, html: str, reply_markup=None) -> dict:
    """Envía un mensaje enriquecido. Lanza TelegramError si Telegram no lo acepta."""
    client = await _get_client()
    payload = {
        "chat_id": chat_id,
        "rich_message": {"html": html},
    }
    if reply_markup is not None:
        payload["reply_markup"] = json.dumps(reply_markup) if not isinstance(reply_markup, str) else reply_markup
    r = await client.post(f"{TG_API}/sendRichMessage", json=payload)
    data = r.json()
    if not data.get("ok"):
        raise TelegramError(data)
    return data
