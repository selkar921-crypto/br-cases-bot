import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN", "ВСТАВЬ_ТОКЕН_ЛОКАЛЬНО")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Приветствую! Сайт ещё не готов на 100%, но мы стараемся. "
        "Сайт работает полноценно, но может иметь баги. "
        "Мы создавали сайт, чтобы люди могли получать больше BC, чем донатили. "
        "Если хотите что-то добавить или сообщить об ошибке — напишите в поддержку."
    )

async def support(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🆘 Написать в поддержку", url="https://t.me/BrCasespoder")]]
    await update.message.reply_text(
        "Есть вопросы или нашли баг? Напишите нам в поддержку:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("support", support))
    print("Бот запущен!")
    app.run_polling()
