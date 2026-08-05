from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import os

TOKEN=os.getenv("BOT_TOKEN")

async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 أهلاً بيك في VELOX PUBG\n\n📂 ابعت اسم الملف أو السكن اللي محتاجه.")

async def reply(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📩 تم استلام رسالتك.\nسيتم الرد عليك في أقرب وقت.\n\n🔥 قناة VELOX PUBG")

app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
