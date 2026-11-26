# -----------------------------------------------
# 🔸 SHUBH MUSIC BOT
# 🔹 Developed & Owned by: MADARA
# 📅 Copyright © 2025 – All Rights Reserved
# -----------------------------------------------
from pyrogram import Client, filters, enums
from pyrogram.types import ChatPrivileges
from pyrogram.errors import ChatAdminRequired
from functools import wraps
from MADARAMUSIC import app

# ── KripanshEmojis_by_fStikBot pack IDs ──
_KE_CROWN  = 6129705083501293112   # 👑
_KE_STAR   = 6129915811776698328   # 🌟
_KE_FIRE   = 6129792056589031358   # 🔥
_KE_WARN   = 6129782440157256336   # ⚠️
_KE_OK     = 6129812419028982717   # ✅
_KE_BLOCK  = 6129840374971112593   # 🚫
_KE_SKULL  = 6132184924603554220   # 💀
_KE_ANGRY  = 6129530544620314433   # 🤬
_KE_ELITE  = 6129509499280563691   # 💎
_KE_ANGEL  = 6129518870899203008   # 👼

def ke(eid, fb):
    return fb

def mention(user_id, name):
    return f"[{name}](tg://user?id={user_id})"

def admin_required(*privileges):
    def decorator(func):
        @wraps(func)
        async def wrapper(client, message):
            if not message.from_user:
                await message.reply_text("You are an anonymous admin. Please unhide your account to use this command.")
                return

            member = await message.chat.get_member(message.from_user.id)
            if member.status == enums.ChatMemberStatus.OWNER:
                return await func(client, message)
            elif member.status == enums.ChatMemberStatus.ADMINISTRATOR:
                if not member.privileges:
                    await message.reply_text("Cannot retrieve your admin privileges.")
                    return
                missing_privileges = [priv for priv in privileges if not getattr(member.privileges, priv, False)]
                if missing_privileges:
                    await message.reply_text(f"You don't have the required permissions: {', '.join(missing_privileges)}")
                    return
                return await func(client, message)
            else:
                await message.reply_text("You are not an admin.")
                return
        return wrapper
    return decorator

async def extract_user_and_title(message, client):
    user = None
    title = None

    cmd = message.text.strip().split()[0]
    text = message.text[len(cmd):].strip()

    if message.reply_to_message:
        user = message.reply_to_message.from_user
        if not user:
            await message.reply_text("I can't find the user in the replied message.")
            return None, None, None
        title = text if text else None
    else:
        args = text.strip().split(maxsplit=1)
        if not args:
            await message.reply_text("Please specify a user or reply to a user's message.")
            return None, None, None
        user_arg = args[0]
        try:
            user = await client.get_users(user_arg)
            if not user:
                await message.reply_text("I can't find that user.")
                return None, None, None
        except Exception:
            await message.reply_text("I can't find that user.")
            return None, None, None
        title = args[1] if len(args) > 1 else None

    return user.id, user.first_name, title

def format_promotion_message(chat_name, user_mention, admin_mention, action):
    if action == "promote":
        hdr = f"{ke(_KE_CROWN,'👑')} {ke(_KE_STAR,'🌟')} <b>ᴜsᴇʀ ᴩʀᴏᴍᴏᴛᴇᴅ</b>"
    else:
        hdr = f"{ke(_KE_SKULL,'💀')} {ke(_KE_BLOCK,'🚫')} <b>ᴜsᴇʀ ᴅᴇᴍᴏᴛᴇᴅ</b>"
    return (
        f"{hdr}\n\n"
        f"{ke(_KE_ELITE,'💎')} <b>ᴄʜᴀᴛ :</b> {chat_name}\n"
        f"{ke(_KE_FIRE,'🔥')} <b>ᴜsᴇʀ :</b> {user_mention}\n"
        f"{ke(_KE_CROWN,'👑')} <b>ᴀᴅᴍɪɴ :</b> {admin_mention}"
    )

@app.on_message(filters.command("promote"))
@admin_required("can_promote_members")
async def promote_command_handler(client, message):
    user_id, first_name, title = await extract_user_and_title(message, client)
    if not user_id:
        return
    try:
        member = await client.get_chat_member(message.chat.id, user_id)
        if member.status == enums.ChatMemberStatus.ADMINISTRATOR:
            await message.reply_text("This user is already an admin.")
            return

        await client.promote_chat_member(
            chat_id=message.chat.id,
            user_id=user_id,
            privileges=ChatPrivileges(
                can_change_info=False,
                can_delete_messages=True,
                can_invite_users=True,
                can_pin_messages=True,
                can_restrict_members=False,
                can_promote_members=False,
                can_manage_chat=True,
                can_manage_video_chats=True,
                is_anonymous=False,
            )
        )

        if title:
            try:
                await client.set_administrator_title(message.chat.id, user_id, title)
            except Exception as e:
                await message.reply_text(f"Failed to set title: {e}")

        user_mention = mention(user_id, first_name)
        admin_mention = mention(message.from_user.id, message.from_user.first_name)
        chat_name = message.chat.title
        msg = format_promotion_message(chat_name, user_mention, admin_mention, action="promote")
        await message.reply_text(msg)
    except ChatAdminRequired:
        await message.reply_text("I need to be an admin with promote permissions.")
    except Exception as e:
        await message.reply_text(f"An error occurred: {e}")

@app.on_message(filters.command("fullpromote"))
@admin_required("can_promote_members")
async def fullpromote_command_handler(client, message):
    user_id, first_name, title = await extract_user_and_title(message, client)
    if not user_id:
        return
    try:
        member = await client.get_chat_member(message.chat.id, user_id)
        if member.status == enums.ChatMemberStatus.ADMINISTRATOR:
            await message.reply_text("This user is already an admin.")
            return

        await client.promote_chat_member(
            chat_id=message.chat.id,
            user_id=user_id,
            privileges=ChatPrivileges(
                can_manage_chat=True,
                can_change_info=True,
                can_delete_messages=True,
                can_invite_users=True,
                can_restrict_members=True,
                can_pin_messages=True,
                can_promote_members=True,
                is_anonymous=False,
                can_manage_video_chats=True,
            )
        )

        if title:
            try:
                await client.set_administrator_title(message.chat.id, user_id, title)
            except Exception as e:
                await message.reply_text(f"Failed to set title: {e}")

        user_mention = mention(user_id, first_name)
        admin_mention = mention(message.from_user.id, message.from_user.first_name)
        chat_name = message.chat.title
        msg = format_promotion_message(chat_name, user_mention, admin_mention, action="promote")
        await message.reply_text(msg)
    except ChatAdminRequired:
        await message.reply_text("I need to be an admin with promote permissions.")
    except Exception as e:
        await message.reply_text(f"An error occurred: {e}")

@app.on_message(filters.command("demote"))
@admin_required("can_promote_members")
async def demote_command_handler(client, message):
    user_id, first_name, _ = await extract_user_and_title(message, client)
    if not user_id:
        return
    try:
        member = await client.get_chat_member(message.chat.id, user_id)
        if member.status != enums.ChatMemberStatus.ADMINISTRATOR:
            await message.reply_text("This user is not an admin.")
            return

        await client.promote_chat_member(
            chat_id=message.chat.id,
            user_id=user_id,
            privileges=ChatPrivileges(
                can_change_info=False,
                can_invite_users=False,
                can_delete_messages=False,
                can_restrict_members=False,
                can_pin_messages=False,
                can_promote_members=False,
                can_manage_chat=False,
                can_manage_video_chats=False,
                is_anonymous=False
            )
        )

        user_mention = mention(user_id, first_name)
        admin_mention = mention(message.from_user.id, message.from_user.first_name)
        chat_name = message.chat.title
        msg = format_promotion_message(chat_name, user_mention, admin_mention, action="demote")
        await message.reply_text(msg)
    except ChatAdminRequired:
        await message.reply_text("I need to be an admin with promote permissions.")
    except Exception as e:
        if "CHAT_ADMIN_REQUIRED" in str(e):
            await message.reply_text("I don't have permission to demote this user.")
        else:
            await message.reply_text(f"An error occurred: {e}")