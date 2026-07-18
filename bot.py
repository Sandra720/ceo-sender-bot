import logging
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 CEO Sender Bot is Online on Render!\n\nUse /addgmail email app_password to add account.")

async def add_gmail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        email = context.args[0]
        app_pass = context.args[1]
        await update.message.reply_text(f"✅ Added Gmail: {email}")
        # Later we will save it
    except:
        await update.message.reply_text("Usage: /addgmail your.email@gmail.com your16charpassword")

if name == '__main__':
    print("🤖 Bot starting on Render...")
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("addgmail", add_gmail))
    
    app.run_polling()