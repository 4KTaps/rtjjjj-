import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message

from openai import OpenAI

import os
from dotenv import load_dotenv

load_dotenv()
API = os..getenv("API")
API_chat = os..getenv("API_chat")

client = OpenAI(
    base_url="https://api.langdock.com/openai/eu/v1",
    api_key=API_chat
)

dp = Dispatcher()
@dp.message(Command('start'))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom, {html.bold(message.from_user.full_name)}!")

async def CHAT_API(h:str="No") :
    API_chat = "sk-AiIM8UZWAxo8a7H2JqUI9iR7pPWndltMXzSVrNFtpQuwbA4U7voY_jtxTRuzyRXkbIrgHUjGDfxjnaYBSQUdWw"


    client = OpenAI(
        base_url="https://api.langdock.com/openai/eu/v1",
        api_key=API_chat
    )

    completion = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "user", "content": "TOSHKENT"}
        ]
    )

    return completion.choices[0].message.content
@dp.message()
async def echo_handler(messege: Message) -> None:
    try:
        h= await messege.answer("💋")
        await messege.answer(f"{await CHAT_API(messege.text+"\nuzbekcha yubor")}")
        await h.delete()
    except:
        await  messege.answer("bunday malumot yoq")



async def main() -> None:
    bot = Bot(token=API, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())