from fastapi import APIRouter, Request, Depends
import httpx, os, logging
from app.config import settings


router = APIRouter()
logger = logging.getLogger("telegram")

BASE_URL = settings.telegram_base_url
API_BASE = settings.API_BASE



@router.post("/webhook/telegram")
async def telegram_webhook(request: Request):
    command = await request.json()
    logger.info(f"\n---------------- Got command from Telegram")
    

    if "message" not in command:
        logger.info("---------------    No message in command")
        return {"ok": True}

    chat_id = command["message"]["chat"]["id"]
    text = command["message"].get("text", "")
    logger.info(f"\n---------------- chat_id: {chat_id}, text: {text}")

    if text.startswith("/ping"):
        logger.info("\n---------------    Ping command")
        await send_message(chat_id, "pong ✅")

    elif text.startswith("/task"):
        logger.info("\n---------------    Task command")
        await handle_task_command(chat_id, text)

    elif text.startswith("/list"):
        logger.info("\n---------------    List command")
        await handle_list_command(chat_id)

    else:
        await send_message(chat_id, "❓ פקודה לא מזוהה")

    return {"ok": True}


async def handle_task_command(chat_id: int, text: str):
    
    parts = text.replace("/task", "", 1).strip()
    logger.info(f"\n---------------- Parts: {parts}")
    if not parts:
        logger.info("\n---------------- No parts")
        await send_message(chat_id, "❌ חסר טקסט למשימה")
        return

    if "@" in parts:
        logger.info("\n---------------- Parts with @")
        title, category_name = parts.split("@", 1)
        title = title.strip()
        category_name = category_name.strip()
    else:
        title, category_name = parts, None

    payload = {"title": title, "category_name": category_name}

    async with httpx.AsyncClient() as client:
        logger.info(f"\n---------------- POSTing to tasks")
        r = await client.post(f"{API_BASE}/tasks/", json=payload)

    if r.status_code == 200:
        data = r.json()
        cat = data["category"]["name"] if data.get("category") else "Uncategorized"
        await send_message(chat_id, f"✅ נוספה משימה: {title} (קטגוריה: {cat})")
    else:
        await send_message(chat_id, f"❌ שגיאה: {r.text}")


async def handle_list_command(chat_id: int):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{API_BASE}/tasks/")
    if r.status_code == 200:
        tasks = r.json()
        if not tasks:
            await send_message(chat_id, "📭 אין משימות כרגע")
        else:
            msg = "\n".join(
                [f"{t['id']}. {t['title']} ✅" if t["completed"] else f"{t['id']}. {t['title']}"
                 for t in tasks]
            )
            await send_message(chat_id, f"📋 רשימת משימות:\n{msg}")
    else:
        await send_message(chat_id, f"❌ שגיאה: {r.text}")


async def send_message(chat_id: int, text: str):
    logger.info(f"\n---------------- Sending message to chat {chat_id}: {text}")
    async with httpx.AsyncClient() as client:
        logger.info(f"\n---------------- AsyncClient {chat_id}: {text}")
        r = await client.post(
            f"{BASE_URL}/sendMessage",
            json={"chat_id": chat_id, "text": text}
        )
        logger.info(f"SendMessage response: {r.status_code} {r.text}")
