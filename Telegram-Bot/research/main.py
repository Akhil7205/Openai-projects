import os
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv

# ===============================
# Load environment variables
# ===============================
load_dotenv()
API_TOKEN = os.getenv("TELEGRAM_API_TOKEN")

if not API_TOKEN:
    raise ValueError("⚠️ TELEGRAM_API_TOKEN not found in .env file")

# ===============================
# Configure Logging
# ===============================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

# ===============================
# Initialize Bot and Dispatcher
# ===============================

bot = Bot(
    token=API_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()
# ===============================
# Handlers
# ===============================
@dp.message(Command("start"))
async def start_handler(message: Message):
    """
    Triggered when user sends /start
    """
    await message.answer("👋 Hi! I am Gemini7205 Bot, created by Akhil. How can I assist you?")



@dp.message(Command('help'))
async def helper(message: Message):
    """
    A handler to display the help menu.
    """
    help_command = """
    Hi There, I'm 7205 bot created by Akhil Shinde! Please follow these commands - 
    /start - to start the conversation
    /clear - to clear the past conversation and context.
    /help - to get this help menu.
    I hope this helps. :)
    """
    await message.reply(help_command)


# def clear_past():
#     """A function to clear the previous conversation and context.
#     """
#     reference.response = ""

@dp.message(Command("clear"))
async def clear_handler(message: Message):
    """
    Triggered when user sends /clear
    """
    await message.answer("🧹 Cleared the past conversation and context.")


@dp.message()
async def echo_handler(message: Message):
    """
    Echoes back any text message sent by the user
    """
    await message.answer(f"🪞 You said: <b>{message.text}</b>")

# ===============================
# Main Function
# ===============================
async def main():
    logging.info("🚀 Bot started successfully!")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

# ===============================
# Entry Point
# ===============================
if __name__ == "__main__":
    asyncio.run(main())
