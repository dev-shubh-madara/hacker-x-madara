# -----------------------------------------------
# 🔸 SHUBH MUSIC BOT
# 🔹 Developed & Owned by: MADARA
# 📅 Copyright © 2025 – All Rights Reserved
# -----------------------------------------------
from datetime import datetime
from pyrogram import filters
from pyrogram.types import Message
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto
from config import *
from MADARAMUSIC import app
from MADARAMUSIC.core.call import MADARA
from MADARAMUSIC.utils import bot_sys_stats
from MADARAMUSIC.utils.decorators.language import language
from MADARAMUSIC.utils.inline import supp_markup
from config import BANNED_USERS, PING_IMG_URL
import random


@app.on_message(filters.command("ping", prefixes=["/"]) & ~BANNED_USERS)
@language
async def ping_com(client, message: Message, _):
    start = datetime.now()
    response = await message.reply_photo(
        PING_IMG_URL,
        caption=_["ping_1"].format(app.mention),
    )
    pytgping = await MADARA.ping()
    UP, CPU, RAM, DISK = await bot_sys_stats()
    resp = (datetime.now() - start).microseconds / 1000
    await response.edit_text(
        _["ping_2"].format(resp, app.mention, UP, RAM, CPU, DISK, pytgping),
        reply_markup=supp_markup(_),
    )
