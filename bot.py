import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN", "ВСТАВЬ_ТОКЕН_ЛОКАЛЬНО")
ADMIN_ID = 8634628933  # <-- ЗАМЕНИ НА СВОЙ TELEGRAM ID (число)

withdraw_requests = {}
request_counter = 100000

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

async def withdraw(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📝 Заявка на вывод BC\n\n"
        "Скопируй шаблон ниже, заполни и отправь одним сообщением:\n\n"
        "Ваш ник нейм: \n"
        "Сервер: \n"
        "Сколько хотите вывести: \n\n"
        "Номер заявки присвоится автоматически."
    )

async def handle_withdraw(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global request_counter
    text = update.message.text

    if "Ваш ник нейм:" in text and "Сервер:" in text and "Сколько хотите вывести:" in text:
        request_counter += 1
        req_id = f"#{request_counter}"
        user = update.effective_user
        withdraw_requests[req_id] = {
            "user_id": user.id,
            "username": user.username or user.first_name,
            "text": text
        }

        await update.message.reply_text(
            f"✅ Заявка принята!\n\n"
            f"Номер заявки: {req_id}\n"
            f"Статус: в обработке\n\n"
            f"Мы свяжемся с тобой после проверки."
        )

        admin_text = (
            f"🔔 НОВАЯ ЗАЯВКА НА ВЫВОД\n\n"
            f"Номер: {req_id}\n"
            f"От: @{user.username or 'без username'} (ID: {user.id})\n\n"
            f"{text}"
        )
        try:
            await context.bot.send_message(chat_id=ADMIN_ID, text=admin_text)
        except Exception as e:
            print(f"Не удалось отправить уведомление: {e}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("support", support))
    app.add_handler(CommandHandler("withdraw", withdraw))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_withdraw))
    print("Бот запущен!")
    app.run_polling()
