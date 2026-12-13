
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("⏱ Sandıq kronometri", callback_data="timer")],
        [InlineKeyboardButton("🔗 Yayına get", url="https://www.tiktok.com/live")]
    ]

    await update.message.reply_text(
        "🟡 TIKTOK BOX FINDER BOT\n\n"
        "Salam! Bot işləyir.\n"
        "🎁 Sandıq bildiriş sistemi hazırlanır.\n\n"
        "⏱ Sayaç: /timer 60\n"
        "🏓 Yoxlama: /ping",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🏓 pong! Bot işləyir.")

async def timer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        seconds = int(context.args[0])
        if not 1 <= seconds <= 3600:
            raise ValueError
    except (IndexError, ValueError):
        await update.message.reply_text("İstifadə: /timer 60 (1-3600 saniyə)")
        return

    message = await update.message.reply_text(
        f"🎁 Sandıq sayacı başladı!\n⏳ Qalıb: {seconds} saniyə"
    )

    while seconds > 0:
        await asyncio.sleep(min(5, seconds))
        seconds = max(0, seconds - 5)

        await message.edit_text(
            f"🎁 Sandıq sayacı\n⏳ Qalıb: {seconds} saniyə"
        )

    await message.edit_text("🎉 Sayaç tamamlandı!")

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN əlavə edilməyib!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ping", ping))
    app.add_handler(CommandHandler("timer", timer))

    app.run_polling()

if __name__ == "__main__":
    main()
