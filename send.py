import os
import time
import random
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

api_id = int(os.environ["API_ID"])
api_hash = os.environ["API_HASH"]
session_str = os.environ["SESSION_STRING"]
target = os.environ["TARGET_CHAT"]

if target.lstrip("-").isdigit():
    target = int(target)

# Случайная задержка от 0 до 350 минут (при ручном тесте пропускается)
if os.environ.get("GITHUB_EVENT_NAME") == "schedule":
    delay_seconds = random.randint(0, 350 * 60)
    time.sleep(delay_seconds)

messages = [
    "Привет, Миша! Как дела? Как настроение сегодня?",
    "Миша, привет! Как сам, как настроение?",
    "Здарова, Миш! Как делишки, как настрой?",
    "Привет, Миша! Как проходит день? Как настроение?",
    "Миш, привет! Как ты там, как настроение?"
]

text = random.choice(messages)

with TelegramClient(StringSession(session_str), api_id, api_hash) as client:
    client.send_message(target, text)
