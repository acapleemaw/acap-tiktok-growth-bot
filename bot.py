import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 Selamat datang ke Acap TikTok Growth Bot!\n\n"
        "Pilih arahan:\n"
        "/stats - Statistik follower\n"
        "/ideas - Idea content\n"
        "/help - Bantuan"
    )

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Gunakan /track untuk merekod follower secara manual."
    )

async def ideas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💡 Idea TikTok:\n"
        "1. Video tutorial\n"
        "2. Behind the scenes\n"
        "3. Video trend\n"
        "4. Video menjawab komen"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Gunakan /start untuk menu utama.")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("stats", stats))
app.add_handler(CommandHandler("ideas", ideas))
app.add_handler(CommandHandler("help", help_command))

app.run_polling()
