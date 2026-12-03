
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
HOST = os.environ["RENDER_EXTERNAL_HOSTNAME"]
PORT = int(os.environ.get("PORT", 10000))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 Selamat datang ke Acap TikTok Growth Bot!\n\n"
        "/stats - Statistik follower\n"
        "/ideas - Idea content\n"
        "/track 1234 - Rekod follower\n"
        "/help - Bantuan"
    )

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📊 Gunakan /track 1234 untuk merekod follower.")

async def track(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args or not context.args[0].isdigit():
        await update.message.reply_text("Contoh: /track 1250")
        return
    await update.message.reply_text(
        f"Jumlah follower yang dimasukkan: {int(context.args[0]):,}"
    )

async def ideas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💡 Idea content:\n"
        "1. Tutorial ringkas\n"
        "2. Behind the scenes\n"
        "3. Video menjawab komen\n"
        "4. Siri video bersambung"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("/start /stats /track /ideas")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("stats", stats))
app.add_handler(CommandHandler("track", track))
app.add_handler(CommandHandler("ideas", ideas))
app.add_handler(CommandHandler("help", help_command))

import asyncio

async def main():
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
