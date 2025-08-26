import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# جملة الترحيب
WELCOME_MSG = "هلا بيك! 🌸 أنا بوت Ask Me.\nأرسل أي رسالة وأنا أرد عليك مباشرة ✅"

# أمر /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME_MSG)

# الرد على أي رسالة
async def reply_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    await update.message.reply_text(f"وصلتني رسالتك: {user_message}")

def main():
    # ناخذ التوكن من المتغيرات البيئية
    TOKEN = os.getenv("BOT_TOKEN")

    if not TOKEN:
        print("❌ ماكو توكن! ضيف BOT_TOKEN بالـ Railway variables")
        return

    app = Application.builder().token(TOKEN).build()

    # أوامر و رسايل
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_message))

    # تشغيل البوت
    print("✅ البوت يشتغل...")
    app.run_polling()

if __name__ == "__main__":
    main()
