import os
import sqlite3
import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters

def save(user, message, db="leads.db"):
    with sqlite3.connect(db) as con:
        con.execute("CREATE TABLE IF NOT EXISTS leads (user_id INTEGER, message TEXT)")
        con.execute("CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, message TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'open', created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        con.execute("INSERT INTO leads VALUES (?,?)",(user,message))
        return con.execute("INSERT INTO tickets(user_id,message) VALUES (?,?)",(user,message)).lastrowid

def tickets(db, user=None):
    with sqlite3.connect(db) as con:
        con.execute("CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, message TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'open', created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        if user is None:
            return con.execute("SELECT id,status,message FROM tickets ORDER BY id DESC LIMIT 10").fetchall()
        return con.execute("SELECT id,status,message FROM tickets WHERE user_id=? ORDER BY id DESC LIMIT 10",(user,)).fetchall()

def close_ticket(db, ticket):
    with sqlite3.connect(db) as con:
        return con.execute("UPDATE tickets SET status='closed' WHERE id=? AND status='open'",(ticket,)).rowcount

def db_path():
    return os.getenv("BOT_DB","leads.db")

def admin(user):
    return str(user) in {x.strip() for x in os.getenv("ADMIN_IDS","").split(",")}

async def start(update, context):
    await update.message.reply_text("Send your inquiry to create a ticket. /tickets shows your recent requests.")

async def lead(update, context):
    message=update.message.text.strip()
    if not message or len(message)>3000:
        await update.message.reply_text("Please send 1–3000 characters.")
        return
    ticket=save(update.effective_user.id,message,db_path())
    await update.message.reply_text(f"Ticket #{ticket} created.")

async def listing(update, context):
    rows=tickets(db_path(),update.effective_user.id)
    await update.message.reply_text("\n".join(f"#{i} [{s}] {m[:120]}" for i,s,m in rows) or "No tickets.")

async def queue(update, context):
    if not admin(update.effective_user.id):
        return
    rows=tickets(db_path())
    await update.message.reply_text("\n".join(f"#{i} [{s}] {m[:120]}" for i,s,m in rows) or "No tickets.")

async def close(update, context):
    if not admin(update.effective_user.id):
        return
    if len(context.args)!=1 or not context.args[0].isdigit():
        await update.message.reply_text("Usage: /close ID")
        return
    tickets(db_path())
    changed=close_ticket(db_path(),int(context.args[0]))
    await update.message.reply_text("Closed." if changed else "No open ticket found.")

if __name__=="__main__":
    logging.basicConfig(level=logging.WARNING)
    app=Application.builder().token(os.environ["BOT_TOKEN"]).build()
    for command,handler in (("start",start),("tickets",listing),("queue",queue),("close",close)):
        app.add_handler(CommandHandler(command,handler,filters=filters.ChatType.PRIVATE))
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & filters.TEXT & ~filters.COMMAND,lead))
    app.run_polling()
