# -*- coding: utf-8 -*-

"""
A simple Telegram bot that translates English text to Bengali using the deep_translator library.
"""

import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from deep_translator import GoogleTranslator

# Enable logging to see errors
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- বট টোকেন Environment Variable থেকে লোড করা হচ্ছে ---
# এটি কোডকে আরও নিরাপদ করে তোলে।
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')

# টোকেন পাওয়া না গেলে বট চালু হবে না
if not TELEGRAM_BOT_TOKEN:
    logger.error("টেলিগ্রাম বট টোকেন পাওয়া যায়নি! অনুগ্রহ করে 'TELEGRAM_BOT_TOKEN' environment variable সেট করুন।")
    exit()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    welcome_message = (
        f"নমস্কার {user.first_name}!\n\n"
        "আমি একটি অনুবাদক বট। আমাকে যেকোনো ইংরেজি শব্দ বা বাক্য পাঠান, "
        "আমি সেটিকে বাংলায় অনুবাদ করে দেব।"
    )
    await update.message.reply_html(welcome_message)

async def translate_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Translate the user's message from English to Bengali."""
    user_message = update.message.text
    
    # Show a "typing..." status to the user
    await context.bot.send_chat_action(chat_id=update.effective_message.chat_id, action='typing')

    try:
        # Translate the text from English to Bengali
        translated_text = GoogleTranslator(source='en', target='bn').translate(user_message)
        
        # Send the translated text back to the user
        if translated_text:
            # স্টাইলিশ ক্রেডিট টেক্সট যোগ করা হলো
            credit_text = "ᴅᴇᴠᴇʟᴏᴘᴇᴅ ʙʏ ʀᴀғɪᴀɴ"
            stylish_response = f"{translated_text}\n\n<i>~ {credit_text} ~</i>"
            await update.message.reply_html(stylish_response)
        else:
            await update.message.reply_text("দুঃখিত, আমি এটি অনুবাদ করতে পারিনি।")
        
    except Exception as e:
        logger.error(f"An error occurred: {e}")
        error_message = "দুঃখিত, অনুবাদ করার সময় একটি সমস্যা হয়েছে। অনুগ্রহ করে আবার চেষ্টা করুন।"
        await update.message.reply_text(error_message)

def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token.
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))

    # on non-command i.e message - translate the message from a user
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate_text))

    # Run the bot until the user presses Ctrl-C
    logger.info("Bot is starting...")
    application.run_polling()

if __name__ == '__main__':
    main()

