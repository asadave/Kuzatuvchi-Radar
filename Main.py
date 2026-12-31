
import os
import re
from telethon import TelegramClient, events
from telethon.tl.functions.users import GetFullUserRequest

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
BOT_TOKEN = os.environ["BOT_TOKEN"]

client = TelegramClient(
    "kuzatuvchi_radar",
    API_ID,
    API_HASH
)

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    if not event.is_private:
        return

    text = (event.raw_text or "").strip()

    if text == "/start":
        await event.respond(
            "🔎 KUZATUVCHI RADAR\n\n"
            "Telegram username yuboring.\n"
            "Masalan: @username"
        )
        return

    username = text.lstrip("@")

    if not re.fullmatch(r"[A-Za-z0-9_]{5,32}", username):
        await event.respond("❌ Username noto‘g‘ri.")
        return

    await event.respond("🔍 Ochiq profil tekshirilmoqda...")

    try:
        user = await client.get_entity(username)
        full = await client(GetFullUserRequest(user))

        first = getattr(user, "first_name", "") or ""
        last = getattr(user, "last_name", "") or ""
        about = getattr(full.full_user, "about", "") or ""
        photo = "Bor" if user.photo else "Yo‘q"

        result = (
            "🔎 PROFIL MA'LUMOTLARI\n\n"
            f"👤 Ism: {first} {last}\n"
            f"🔗 Username: @{user.username or 'Yo‘q'}\n"
            f"🆔 ID: {user.id}\n"
            f"📝 Bio: {about or 'Ochiq emas'}\n"
            f"🖼 Profil rasmi: {photo}\n"
            f"🤖 Bot: {'Ha' if user.bot else 'Yo‘q'}\n"
            f"✅ Tasdiqlangan: {'Ha' if user.verified else 'Yo‘q'}\n\n"
            "⚠️ Ma'lumotlar Telegram taqdim etgan "
            "ochiq profil ma'lumotlaridir."
        )

        await event.respond(result)

    except ValueError:
        await event.respond("❌ Bunday ochiq username topilmadi.")
    except Exception:
        await event.respond(
            "⚠️ Profilni olishning imkoni bo‘lmadi. "
            "Username yoki Telegram ruxsatlarini tekshiring."
        )

async def main():
    await client.start(bot_token=BOT_TOKEN)
    print("KUZATUVCHI RADAR IS RUNNING")
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())
