from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters. ContextTypes
import asyncio
import os

TOKEN = os.getenv("TOKEN")

punteggi = {}

async def handle_photo(update: Update, context: ContextTypes:DEFAULT_TYPE):
    user_id = update.effective_user.id

    await update.message.reply_text("analizzando i dati")
    
    await asyncio.sleep(2)

    punteggi[user_id] += 1
  
    await update.message.reply_text(
        f"Complimenti hai risolto il caso! 🕵️\nCasi risolti: {punteggi[user_id]}"
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

print("Bot avviato...")
app.run_polling()