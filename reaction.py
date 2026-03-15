from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import os

# Emojis
reactions = ["🔥","❤️","👍","⚡","😎"]

# Bot logic
async def react(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message or update.channel_post:
        emoji = " ".join(reactions)
        chat_id = update.message.chat.id if update.message else update.channel_post.chat.id
        await context.bot.send_message(chat_id=chat_id, text=emoji)

# Get bot token from environment variable
TOKEN = os.environ.get("8649891550:AAFM6ckgzrWq1xamaxBQF6xRTg4neQXzKkk")

# Build app with longer timeout
app = (
    ApplicationBuilder()
    .token(TOKEN)
    .connect_timeout(60)
    .read_timeout(60)
    .build()
)

# Handler
app.add_handler(MessageHandler(filters.ALL, react))

print("Bot Running...")

# Start polling
app.run_polling()
