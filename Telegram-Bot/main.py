import os
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv
import google.generativeai as genai

# ===============================
# Load environment variables
# ===============================
load_dotenv()
API_TOKEN = os.getenv("TELEGRAM_API_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not API_TOKEN:
    raise ValueError("⚠️ TELEGRAM_API_TOKEN not found in .env file")
if not GEMINI_API_KEY:
    raise ValueError("⚠️ GEMINI_API_KEY not found in .env file")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)
model_name = "gemini-2.0-flash"
model = genai.GenerativeModel(model_name)

# Memory reference
class Reference:
    def __init__(self) -> None:
        self.response = ""

reference = Reference()

# Answer mode (default = long)
ANSWER_MODE = "long"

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
    await message.answer("👋 Hi! I am Gemini7205 Bot, created by Akhil.\nUse /short for brief replies and /long for detailed replies.\n/help for all commands.")

@dp.message(Command("help"))
async def helper(message: Message):
    help_command = """
    Hi There, I'm 7205 bot created by Akhil Shinde! Please follow these commands - 
    /start - to start the conversation
    /clear - to clear the past conversation and context.
    /short - switch to short replies (2-3 sentences).
    /long - switch to detailed replies.
    /help - to get this help menu.
    """
    await message.reply(help_command)

@dp.message(Command("clear"))
async def clear_handler(message: Message):
    reference.response = ""
    await message.answer("🧹 Cleared the past conversation and context.")

@dp.message(Command("short"))
async def short_handler(message: Message):
    global ANSWER_MODE
    ANSWER_MODE = "short"
    await message.answer("✅ Switched to SHORT mode (brief replies).")

@dp.message(Command("long"))
async def long_handler(message: Message):
    global ANSWER_MODE
    ANSWER_MODE = "long"
    await message.answer("✅ Switched to LONG mode (detailed replies).")

@dp.message()
async def chat_handler(message: Message):
    """
    Handle normal chat messages and send them to Gemini.
    """
    logging.info(f"USER: {message.text}")

    # Adjust prompt & generation settings based on mode
    if ANSWER_MODE == "short":
        generation_config = {"max_output_tokens": 60}
        user_prompt = f"Answer briefly (2-3 sentences): {message.text}"
    else:
        generation_config = {"max_output_tokens": 250}
        user_prompt = f"Give a detailed explanation: {message.text}"

    # Generate response from Gemini
    response = model.generate_content(
        [
            {"role": "assistant", "parts": reference.response},
            {"role": "user", "parts": user_prompt}
        ],
        generation_config=generation_config
    )

    reply = response.text
    reference.response = reply

    logging.info(f"Gemini: {reply}")
    await message.answer(reply)

# ===============================
# Main Function
# ===============================
async def main():
    logging.info("🚀 Bot started successfully!")
    await dp.start_polling(bot)

# ===============================
# Entry Point
# ===============================
if __name__ == "__main__":
    asyncio.run(main())
