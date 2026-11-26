
import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

def get_eur():
    try:
        r = requests.get("https://api.frankfurter.app/latest?from=EUR&to=USD", timeout=10).json()
        return r["rates"]["USD"]
    except:
        return 0

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("EUR Bot চালু ✅\n/signal লিখে সিগন্যাল নাও")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    price = get_eur()
    if price == 0:
        await update.message.reply_text("দাম আনতে পারি নাই, আবার চেষ্টা করো")
        return
    if price > 1.08:
        sig = "SELL ⬇️"
    else:
        sig = "BUY ⬆️"
    await update.message.reply_text(f"EUR/USD: {price}\nSignal: {sig}\nTP: 20 pips | SL: 15 pips")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("signal", signal))
app.run_polling()
