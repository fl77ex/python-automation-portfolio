import os, sqlite3
from telegram.ext import Application, CommandHandler, MessageHandler, filters

def save(user, message, db='leads.db'):
    with sqlite3.connect(db) as con:
        con.execute('CREATE TABLE IF NOT EXISTS leads (user_id INTEGER, message TEXT)')
        con.execute('INSERT INTO leads VALUES (?, ?)', (user, message))

async def start(update, context):
    await update.message.reply_text('Welcome! Send your inquiry.')

async def lead(update, context):
    save(update.effective_user.id, update.message.text)
    await update.message.reply_text('Thank you. Your inquiry was recorded.')

if __name__ == '__main__':
    app = Application.builder().token(os.environ['BOT_TOKEN']).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, lead))
    app.run_polling()
