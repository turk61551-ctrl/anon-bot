from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os

TOKEN = os.getenv("TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID"))

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.text:
        await context.bot.send_message(
            chat_id=OWNER_ID,
            text=f"رسالة مجهولة:\n\n{update.message.text}"
        )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_message))
app.run_polling()
